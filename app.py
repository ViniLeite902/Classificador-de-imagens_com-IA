from flask import Flask, render_template, request, jsonify
from teachable_machine import TeachableMachine
from PIL import Image
import tempfile
import os
import unicodedata

app = Flask(__name__)

# Carregar inteligência artificial
modelo = TeachableMachine(
    model_path="modelo/keras_model.h5",
    labels_file_path="modelo/labels.txt"
)

# Informações sobre os materiais
materiais = {
    "papel": {
        "nome": "Papel",
        "lixeira": "Lixeira Azul",
        "descricao": "Descarte papéis limpos e secos na coleta seletiva.",
        "curiosidade": (
            "O papel pode ser reciclado várias vezes, dependendo da "
            "qualidade das fibras."
        )
    },
    "metal": {
        "nome": "Metal",
        "lixeira": "Lixeira Amarela",
        "descricao": "Descarte latas e outros metais recicláveis.",
        "curiosidade": (
            "O alumínio pode ser reciclado diversas vezes sem perder "
            "suas principais propriedades."
        )
    },
    "papelao": {
        "nome": "Papelão",
        "lixeira": "Lixeira Azul",
        "descricao": "Caixas de papelão limpas e secas podem ser recicladas.",
        "curiosidade": (
            "O papelão reciclado pode ser utilizado na fabricação de "
            "novas embalagens."
        )
    },
    "vidro": {
        "nome": "Vidro",
        "lixeira": "Lixeira Verde",
        "descricao": (
            "Garrafas e potes de vidro podem ser destinados à reciclagem."
        ),
        "curiosidade": (
            "O vidro pode ser reciclado repetidamente sem perder "
            "sua qualidade."
        )
    },
    "plastico": {
        "nome": "Plástico",
        "lixeira": "Lixeira Vermelha",
        "descricao": (
            "Embalagens plásticas devem estar preferencialmente "
            "limpas e vazias."
        ),
        "curiosidade": (
            "Existem vários tipos de plástico, com diferentes "
            "possibilidades de reciclagem."
        )
    }
}


def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(
        caractere for caractere in texto
        if unicodedata.category(caractere) != "Mn"
    )
    return texto


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def identificar():

    if "imagem" not in request.files:
        return jsonify({"erro": "Nenhuma imagem recebida."}), 400

    arquivo = request.files["imagem"]

    if not arquivo.filename:
        return jsonify({"erro": "Arquivo vazio."}), 400

    caminho_temporario = None

    try:
        # Validar e preparar a imagem
        imagem = Image.open(arquivo.stream).convert("RGB")

        with tempfile.NamedTemporaryFile(
            suffix=".jpg", delete=False
        ) as temporario:
            caminho_temporario = temporario.name
            imagem.save(caminho_temporario, format="JPEG")

        # Classificar imagem
        resultado = modelo.classify_image(caminho_temporario)

        nome_original = resultado["class_name"]
        material_detectado = normalizar(
            nome_original.split(" ", 1)[-1]
        )

        confianca = float(resultado["class_confidence"]) * 100

        # Evitar resultados com confiança muito baixa
        if confianca < 60:
            return jsonify({
                "identificado": False,
                "mensagem": (
                    "Não conseguimos identificar o material com segurança."
                )
            })

        # Localizar informações do material
        informacoes = materiais.get(material_detectado)

        if informacoes is None:
            return jsonify({
                "identificado": False,
                "mensagem": "Categoria não reconhecida pelo sistema."
            })

        return jsonify({
            "identificado": True,
            "material": informacoes["nome"],
            "confianca": confianca,
            "lixeira": informacoes["lixeira"],
            "descricao": informacoes["descricao"],
            "curiosidade": informacoes["curiosidade"]
        })

    except Exception as erro:
        print("Erro:", erro)
        return jsonify({
            "erro": "Não foi possível analisar a imagem."
        }), 500

    finally:
        if caminho_temporario and os.path.exists(caminho_temporario):
            os.remove(caminho_temporario)


if __name__ == "__main__":
    app.run(debug=True)
