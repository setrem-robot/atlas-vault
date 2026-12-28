<div align="center">

<img src="fontes/identidade/atlas-olhos-1024.png" width="150" alt="Os olhos da Atlas: dois quadrados arredondados em azul-ciano">

# Conheça a Atlas

**Um robô que conversa, tem rosto e está aprendendo a andar.**

Feito por estudantes de Engenharia de Computação da SETREM, em Três de Maio (RS).

</div>

Você não precisa entender de tecnologia para ler esta página. Ela conta o que a Atlas é, como funciona e o que falta. Quem quiser os detalhes técnicos encontra os caminhos no final.

## O que é a Atlas

A Atlas é um robô móvel criado para circular pelo campus e conversar com quem chega perto. Tem três partes:

| Parte | O que faz |
|---|---|
| **A cara** | Uma tela com olhos e boca. É por ela que a Atlas ouve, pensa, fala e mostra emoções. |
| **O corpo** | Uma base de aço com rodas e motores, coberta por peças feitas em impressora 3D. |
| **O controle** | Um aplicativo de celular para dirigir o robô e ver como ele está. |

O "cérebro" é um **Raspberry Pi 5**, um computador completo do tamanho de um cartão de crédito.

## Como ela funciona

![Dois caminhos em passos. Conversar: ouvir, pensar, falar e reagir. Dirigir: tocar na seta, o robô receber, andar e guardar os dados.](anexos/como-a-atlas-funciona.png)

Para conversar, basta chamar pelo nome e perguntar. Por exemplo: *"Atlas, que horas são?"*

A inteligência artificial roda **dentro do próprio robô**. Ela não precisa da internet para pensar na resposta.

## O rosto

O rosto muda conforme o que está acontecendo. Assim, quem está na frente sabe se ela está ouvindo, pensando ou falando.

![Seis expressões da Atlas: feliz, ouvindo, pensando, falando, dormindo e brava](anexos/rostos-da-atlas.png)

## O aplicativo

![Quatro telas do aplicativo: dirigir, ver como ela está, ver o histórico e ver o caminho no mapa](anexos/telas-do-app.png)

*Os números, a bateria e o caminho destas telas são exemplos de demonstração. O mapa é do © OpenStreetMap.*

Para dirigir, a pessoa segura uma seta. Quando solta, o aplicativo manda o robô parar. Se o celular perder a conexão, o robô foi programado para parar sozinho em cerca de um segundo.

## Como ela aprendeu

A Atlas foi treinada com perguntas e respostas sobre ela mesma, a faculdade e assuntos do dia a dia. Depois, fez uma prova de 72 perguntas.

![Gráfico de barras da prova: os modelos prontos acertaram 34 e 42 de 72; o modelo treinado para a Atlas, em azul, acertou 64](anexos/evolucao-llm.png)

O modelo pronto acertava 42. Depois do treino, passou a acertar **64 de 72**. Ela ainda erra, e por isso não deve ser usada como fonte segura de informação.

## O que já funciona e o que falta

Situação em 27 de dezembro de 2026:

| | Situação |
|---|---|
| 🟡 Conversar por voz | Já conversou no robô, mas hoje ele quase não entende: o microfone está com ruído. A correção está pronta e falta instalar. |
| ✅ Rosto com expressões | Funciona no robô. |
| ✅ Aplicativo | Publicado para Android. |
| 🟡 Melhorias mais recentes | Prontas e testadas no computador. Falta instalar no robô. |
| 🟡 Andar | O programa está pronto e testado com motores simulados. **Nenhum motor de verdade girou com ele ainda.** |
| 🟡 Saber onde está (GPS) | O programa existe. Falta a peça funcionar no robô. |
| 🔴 Site | Fora do ar no momento. |
| ⬜ Andar sozinha | Ainda não existe. É um objetivo para o futuro. |

O primeiro teste dos motores será com as rodas fora do chão, por segurança.

## Palavras que aparecem por aqui

| Palavra | Em linguagem simples |
|---|---|
| **Inteligência artificial (IA)** | Programa treinado com muitos exemplos para entender e escrever textos. |
| **Bluetooth** | Ligação sem fio de curta distância, a mesma dos fones de ouvido. |
| **Servidor, ou nuvem** | Um computador que fica ligado para guardar os dados do robô. |
| **Telemetria** | Os dados que o robô envia sobre si mesmo, como a temperatura. |
| **Código aberto** | Qualquer pessoa pode ver como o projeto foi feito. |
| **Repositório** | Uma pasta na internet com os arquivos de um projeto e todo o seu histórico. |

A lista completa está no [glossário](wiki/meta/glossario.md).

## Quero saber mais

| Se você quer… | Vá para |
|---|---|
| Ver o código da **cara** | [atlas_ai_v2](https://github.com/setrem-robot/atlas_ai_v2) |
| Ver o código do **corpo** e da nuvem | [orquestrador](https://github.com/setrem-robot/orquestrador) |
| Ver o código do **aplicativo** | [aplicativo](https://github.com/setrem-robot/aplicativo) |
| Entender a parte técnica | [Arquitetura](wiki/arquitetura/visao-geral.md) |
| Saber a situação detalhada | [Estado atual](wiki/estado/atual.md) |
| Ver a história do projeto | [Linha do tempo](wiki/historico/linha-do-tempo.md) |
| Ver o que vem pela frente | [Onde queremos ir](wiki/planejamento/onde-queremos-ir.md) |

As páginas técnicas foram escritas no [Obsidian](https://obsidian.md), um programa de anotações. Aqui no GitHub alguns links entre elas aparecem como `[[texto]]` e não abrem com um clique. Para navegar por tudo, baixe este repositório e abra a pasta no Obsidian, começando por `INICIO.md`.

---

<div align="center">

**SETREM · Engenharia de Computação · Três de Maio, RS**

</div>
