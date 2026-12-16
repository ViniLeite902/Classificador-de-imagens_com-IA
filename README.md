**Identificação inteligente de materiais recicláveis com inteligência artificial.**

**Autor:** Vinicius Lorenzon Leite

---

## 🌱 Descrição do projeto

O **EcoVision** é um site que utiliza inteligência artificial para identificar materiais recicláveis por meio da câmera. A proposta é ajudar as pessoas a reconhecer alguns tipos de resíduos e descobrir em qual lixeira da coleta seletiva eles devem ser descartados.

O projeto foi desenvolvido como uma aplicação prática de tecnologia e sustentabilidade, aproximando a inteligência artificial da educação ambiental.

### Objetivo

Facilitar a identificação e a separação de materiais recicláveis, oferecendo uma orientação simples ao usuário.

### Possíveis aplicações

- Apoiar atividades de educação ambiental em escolas.
- Ajudar pessoas que têm dúvidas sobre a separação de resíduos.
- Ser utilizado em campanhas de conscientização sobre reciclagem.
- Servir como base para futuras ferramentas de apoio à coleta seletiva.

## 🛠️ Funções e recursos

O EcoVision possui os seguintes recursos:

- **Acesso à câmera:** permite capturar a imagem de um material apresentado pelo usuário.
- **Identificação por IA:** utiliza um modelo treinado no Teachable Machine para classificar cinco categorias:
  - Papel
  - Papelão
  - Plástico
  - Vidro
  - Metal
- **Orientação de descarte:** apresenta a cor da lixeira correspondente à categoria identificada.
- **Nível de confiança:** exibe a confiança indicada pelo modelo para a classificação. Esse valor é uma estimativa do modelo e não garante que a identificação esteja correta.
- **Curiosidades:** apresenta uma informação relacionada ao material identificado.
- **Área de feedback:** mostra uma opção para o usuário informar quando a IA não acertar. Nesta versão, o botão é apenas demonstrativo e ainda não envia imagens ou mensagens.

### Tecnologias utilizadas

- **Python:** linguagem utilizada no processamento da identificação.
- **Flask:** criação do servidor e comunicação entre o site e o modelo.
- **Teachable Machine:** treinamento e exportação do modelo de classificação.
- **HTML:** estrutura das páginas.
- **CSS:** aparência e organização visual.
- **JavaScript:** acesso à câmera e envio da imagem para análise.

## 📸 Demonstração

O funcionamento básico do EcoVision segue estas etapas:

1. O usuário abre o site.
2. Clica em **Iniciar câmera** e permite o acesso à câmera no navegador.
3. Posiciona um material diante da câmera.
4. Clica em **Identificar material**.
5. O sistema apresenta a categoria identificada, a confiança do modelo, a lixeira indicada e uma curiosidade.

### Capturas de tela

Adicione imagens do projeto nesta seção para mostrar o site e um exemplo de identificação.

Sugestão de organização dos arquivos:

```text
ecovision/
├── README.md
└── docs/
    └── imagens/
        ├── tela-inicial.png
        └── resultado-identificacao.png
```

