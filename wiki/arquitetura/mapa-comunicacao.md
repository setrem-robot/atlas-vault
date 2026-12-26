---
title: "Mapa de comunicação — atual e legado"
tipo: arquitetura
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - arquitetura
---

# Mapa de comunicação — atual e legado

> [!info] Conferido no código em 26/12/2026
> Os diagramas mostram o que está escrito. No Pi rodam só RobotEye, Mosquitto e `telemetria`. Ver [[wiki/estado/atual#O que está no ar hoje|o que está no ar]].

## Controle atual implementado

```mermaid
flowchart LR
  A[App Flutter] -->|BLE NUS - JSON por linha| P[Ponte BLE no Pi - RobotEye]
  P -->|robo/comando/entrada| B[Broker local único]
  B -.->|só mostra os comandos| W[Página web do robô]
  B -->|switch de IA| C[Face - RobotEye]
  B --> O[Orquestrador]
  O -->|robo/motores/comando| M[Motores]
  O -->|robo/wifi/comando| F[Wi-Fi]
  O -.->|robo/voz/falar| V[Consumidor de fala pendente]
  O -.->|robo/rota/comando| N[Navegação pendente]
  M --> D[Drivers STEP e DIR]
```

Setas tracejadas terminam em consumidores que ainda faltam. A seta para drivers representa implementação encontrada, não teste físico realizado agora.

## Telemetria e banco

```mermaid
flowchart LR
  G[GPS - serviço existente] --> O[Orquestrador]
  M[Estado comandado dos motores] --> O
  W[Estado Wi-Fi] --> O
  B[Bateria - produtor pendente] -.-> O
  S1[telemetria - saúde do Pi] -->|robo/telemetria/sistema| L
  S2[RobotEye - escuta e ia, só números] -->|robo/telemetria/escuta e ia| L
  O -->|robo/telemetria/#| L[Mosquitto local]
  L -->|bridge out QoS 1, por VPN| R[Broker na VM do LARCC]
  R --> I[Ingestor]
  I --> T[(TimescaleDB)]
  T --> F[FastAPI de leitura]
  F -->|Bearer| A[App - Agora, Trajeto, Histórico, Eventos]
  F -->|Rotas públicas| S[Site estático]
```

## Caminho legado, removido

O firmware do ESP32 e o `serial_ingestor` saíram do repositório em 14/09/2026 (orquestrador `aab4f69`). Este diagrama é histórico.

```mermaid
flowchart LR
  A[App] --> E[ESP32]
  E -->|Serial| S[serial_ingestor no Pi]
  S -->|robo/comando/entrada| B[Broker local]
```

O relatório anterior usava SPP nesse caminho. O último firmware, antes de ser removido, usava BLE. Não misturar as duas versões. O destino MQTT é compartilhado, permitindo manter o restante dos serviços.

## Conversa e expressão

```mermaid
flowchart LR
  M[Microfone] --> H[Vosk ou Whisper]
  H --> G[Gatilho e transcrição]
  W[Painel ou terminal] --> A[Assistant]
  G --> A
  A --> L[Ollama - rede ou local]
  A -->|contas, xingamento e piadas, sem modelo| S
  L --> S[Frases e Speaker]
  S --> T[Edge, Piper ou Kokoro]
  T --> O[Áudio]
  S --> E[Eventos]
  E --> F[Face]
```

Os endereços e portas estão em [[wiki/configuracao/setup-completo]]. Os payloads ficam em [[wiki/api/contrato-mqtt]].

## Fontes e conferência

- [orquestrador/pi/services/orquestrador/src/orquestrador/main.py](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/services/orquestrador/src/orquestrador/main.py)
- [RobotEye/src/roboteye/ble/nus.py](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/src/roboteye/ble/nus.py)
- [RobotEye/COMO-FUNCIONA.md](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/COMO-FUNCIONA.md)

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
