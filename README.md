# 🏗️ Automação e Controle em Nuvem de Elevador LEGO NXT (Indústria 4.0)

Sistema ciberfísico desenvolvido na Unidade Curricular de **Programação e Testes de Aplicativos Multiplataformas** do **SENAI**. O projeto integra um aplicativo móvel nativo em Android, uma interface desktop/gateway em Python e o banco de dados em nuvem **Firebase Realtime Database** para acionar e monitorar em tempo real um protótipo de elevador **LEGO Mindstorms NXT**.
---

## 🔄 Arquitetura e Funcionamento do Sistema

![Diagrama do Projeto](projeto%20final.png)

O sistema opera com comunicação bidirecional e sincronização em tempo real via Wi-Fi e Bluetooth:

1. **Aplicativo Mobile (`ElevadorNXT-GitHub/app-android/`):** Desenvolvido no **Android Studio** e instalado diretamente no smartphone via depuração USB. Permite enviar comandos remotos de subida, descida, parada e ajuste de potência pela rede Wi-Fi diretamente para a nuvem.
2. **Nuvem em Tempo Real (Firebase):** O **Firebase Realtime Database** atua como ponte de sincronização de baixa latência, armazenando o estado do elevador (`status_robo`), os comandos ativos (`comando_app`) e a velocidade configurada.
3. **Gateway & Interface Desktop (`ElevadorNXT-GitHub/app-web/`):** Código em **Python** (`elevador.py`) desenvolvido no **VS Code** com interface gráfica **Tkinter**. Ele escuta as alterações do Firebase em tempo real e transmite os comandos locais via **Bluetooth Serial** diretamente para o bloco controlador do LEGO NXT.
4. **Hardware (Protótipo NXT):** Recebe os sinais sem fio e aciona o **Servo Motor NXT (Porta A)** com parada imediata de segurança (`parar_motor`) ao soltar o comando.

---

## 📱 Interfaces do Sistema

### Painel Desktop & Gateway (Python / Tkinter)
![Painel de Controle Python](telinha.png)

### Aplicativo Mobile (Android Studio)
| Tela Inicial | Painel de Controle |
| :---: | :---: |
| ![Tela Inicial Android](tela%201.png) | ![Painel de Controle Android](tela%202.png) |

---

## ⚙️ Especificações Técnicas e Resultados

* **Controlador:** LEGO Mindstorms NXT (Alimentação 9V DC — bateria NXT)
* **Atuador:** Servo Motor NXT conectado na Porta A
* **Interface Desktop & Gateway:** Python (biblioteca Tkinter) no VS Code
* **Aplicativo Mobile:** Android Nativo (Android Studio)
* **Banco de Dados em Nuvem:** Firebase Realtime Database
* **Comunicação Local:** Bluetooth Serial (`COM14` — Taxa de transmissão de `9600 bps`)
* **Controle de Potência:** Ajuste dinâmico funcional de `70%` a `100%` (padrão em `75%`)
* **Segurança Operacional:** Interrupção imediata do motor (`parar_motor`) ao soltar o acionamento e telemetria contínua de status.

---

## 🔒 Nota de Segurança

Em conformidade com as boas práticas de segurança da informação, os arquivos sensíveis de credenciais (`google-services.json` no Android e chaves/tokens de acesso ao Firebase no script Python) foram removidos antes da publicação deste repositório público.

---

## 🚀 Como Executar

1. **Configurar o Firebase:** Crie um projeto no Firebase Realtime Database e adicione suas próprias credenciais (`google-services.json` na pasta do app Android e a URL/chave correspondente no script `elevador.py`).
2. **Parear o LEGO NXT:** Conecte o bloco NXT via Bluetooth ao computador e verifique a porta serial correspondente (ex: `COM14`).
3. **Iniciar o Gateway Python:** Execute o script `elevador.py` no VS Code para abrir o painel Tkinter e iniciar a escuta da nuvem.
4. **Controlar pelo Celular:** Instale o app pelo Android Studio via USB e envie os comandos de movimentação e velocidade em tempo real.
