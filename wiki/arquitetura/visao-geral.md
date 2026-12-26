---
title: "Arquitetura — responsabilidades e fronteiras"
tipo: arquitetura
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - arquitetura
---

# Arquitetura — responsabilidades e fronteiras

A Atlas combina uma plataforma física, três repositórios de software e um repositório acadêmico. Os programas executam em ambientes diferentes: celular, Raspberry Pi e servidor/PC da nuvem. Uma máquina de IA na rede é opcional; desde 22/11/2026 o robô usa só o modelo local.

| Pasta local | Repositório | Responsabilidade | Executa onde |
|---|---|---|---|
| `app` | `setrem-robot/aplicativo` | Direção BLE, rota planejada e consulta de dados | Celular; alvos adicionais no projeto Flutter |
| `orquestrador` | `setrem-robot/orquestrador` | Roteamento, motores, GPS, Wi-Fi, saúde do Pi, nuvem e site | Pi e host Docker |
| `RobotEye` | `setrem-robot/atlas_ai_v2` | Face, voz, IA, escuta, BLE e painel local | Pi ou ambiente de desenvolvimento |
| Sem checkout de trabalho | `doc-interdisciplinar-4-semestre` | Relatório LaTeX | Compilação documental |
| Sem checkout de trabalho | `.github` | Apresentação da organização | GitHub |

## Onde cada coisa roda

```mermaid
flowchart TB
    subgraph CEL["📱 CELULAR"]
        APP["app<br/>Flutter · Dart"]
    end

    subgraph PI["🤖 RASPBERRY PI 5 — 4 nucleos, 8 GB"]
        direction TB
        RE["RobotEye<br/>face · voz · IA · escuta · ponte BLE"]
        BUS{{"Mosquitto<br/>127.0.0.1:1883"}}
        TEL["telemetria<br/>saúde do Pi"]
        ORQ["orquestrador<br/>roteador de comandos"]
        SRV["motores · gps · wifi"]
    end

    subgraph VM["☁️ NUVEM (VM do LARCC)"]
        ING["ingestor"]
        DB[("TimescaleDB<br/>hypertable telemetria")]
        API["API de leitura<br/>FastAPI"]
    end

    APP -->|"BLE · NUS · JSON"| RE
    RE -->|"robo/comando/entrada"| BUS
    BUS -.->|"nao instalado"| ORQ
    ORQ -.-> SRV
    ORQ -.->|"espelha gps, motores, bateria e wifi"| BUS
    TEL -->|"robo/telemetria/sistema"| BUS
    BUS -->|"bridge: so robo/telemetria/#"| ING
    ING --> DB --> API
    API -->|"HTTP com token"| APP

    style ORQ stroke-dasharray: 5 5
    style SRV stroke-dasharray: 5 5
```

As linhas tracejadas são o que **existe em código e não está instalado no Pi**.
É por isso que o robô conversa e não anda — ver [[wiki/estado/atual]]. Conferido no código em 26/12/2026; a lista do que está no Pi é de 12/09.

## Fronteiras importantes

**Comandos:** entram no Pi pelo BLE do RobotEye e chegam ao tópico `robo/comando/entrada`. O orquestrador roteia; o serviço de destino executa. A API de nuvem é de leitura e não comanda motores.

**Informações:** o orquestrador espelha gps, motores, bateria e wifi; `telemetria` (saúde do Pi) e o RobotEye (`escuta` e `ia`, só números) publicam direto; a bridge envia apenas `robo/telemetria/#`; o ingestor grava; a API lê; app e site apresentam.

**Conversa:** microfone/painel/terminal → Assistant → Ollama → Speaker → áudio e eventos visuais. A página do robô lê o MQTT só para mostrar comandos, e a face lê o switch de IA do app. Ainda não há integração da IA com bateria/GPS nem consumo de `robo/voz/falar`.

**Retirada do ESP32:** o transporte direto no Pi já existe, preservando os UUIDs NUS e o formato JSON. O firmware e o `serial_ingestor` foram removidos do repositório em 14/09/2026 (`aab4f69`). Falta o ensaio de direção sem a placa.

**Autonomia:** o código de rota aceita e encaminha pontos; não foi encontrado serviço que execute navegação. Hoje a descrição tecnicamente sustentada é plataforma teleoperada com assistente conversacional e infraestrutura de telemetria.

Veja [[wiki/arquitetura/mapa-comunicacao]], [[wiki/modulos/index]] e [[wiki/decisoes/registro]].

## Fontes e conferência

- [orquestrador/README.md](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/README.md)
- [app/COMO-FUNCIONA.md](https://github.com/setrem-robot/aplicativo/blob/0b418e32684b4b6503c750fdcec5ca5ba45e8336/COMO-FUNCIONA.md)
- [RobotEye/src/roboteye/ble/mqtt.py](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/src/roboteye/ble/mqtt.py)
- [RobotEye/src/roboteye/web/comandos.py](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/src/roboteye/web/comandos.py)

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
