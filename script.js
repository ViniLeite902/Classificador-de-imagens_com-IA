const video = document.getElementById("video");
const startButton = document.getElementById("start-camera");
const identifyButton = document.getElementById("identify");
const placeholder = document.getElementById("camera-placeholder");
const message = document.getElementById("message");

let cameraStream = null;

// Iniciar câmera
startButton.addEventListener("click", async () => {
    try {
        cameraStream = await navigator.mediaDevices.getUserMedia({
            video: { facingMode: "environment" }
        });

        video.srcObject = cameraStream;
        video.style.display = "block";
        placeholder.style.display = "none";

        identifyButton.disabled = false;
        startButton.textContent = "Câmera iniciada";
        message.textContent = "Câmera pronta! Posicione um material.";

    } catch (error) {
        message.textContent = "Não foi possível acessar a câmera.";
        console.error(error);
    }
});

// Tirar uma imagem e enviar para o Python
identifyButton.addEventListener("click", async () => {
    if (!video.videoWidth) {
        message.textContent = "Aguarde a câmera iniciar.";
        return;
    }

    identifyButton.disabled = true;
    message.textContent = "Analisando imagem...";

    const canvas = document.createElement("canvas");
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const context = canvas.getContext("2d");
    context.drawImage(video, 0, 0);

    canvas.toBlob(async (blob) => {
        try {
            const formData = new FormData();
            formData.append("imagem", blob, "captura.jpg");

            const response = await fetch("/predict", {
                method: "POST",
                body: formData
            });

            const resultado = await response.json();

            if (!response.ok) {
                throw new Error(resultado.erro || "Erro na identificação.");
            }

            if (!resultado.identificado) {
                document.getElementById("result").classList.remove("hidden");
                document.getElementById("material").textContent = "Não identificado";
                document.getElementById("confidence").textContent =
                    resultado.mensagem;
                document.getElementById("bin-name").textContent = "Tente novamente";
                document.getElementById("bin-description").textContent =
                    "Posicione um material de cada vez, com boa iluminação.";
                document.getElementById("fact").textContent =
                    "A IA precisa reconhecer o objeto antes de indicar o descarte.";
            } else {
                document.getElementById("result").classList.remove("hidden");

                document.getElementById("material").textContent =
                    resultado.material;

                document.getElementById("confidence").textContent =
                    "Confiança: " + resultado.confianca.toFixed(2) + "%";

                document.getElementById("bin-name").textContent =
                    resultado.lixeira;

                document.getElementById("bin-description").textContent =
                    resultado.descricao;

                document.getElementById("fact").textContent =
                    resultado.curiosidade;
            }

            message.textContent = "Análise concluída!";

        } catch (error) {
            message.textContent = error.message;
            console.error(error);
        } finally {
            identifyButton.disabled = false;
        }
    }, "image/jpeg");
});