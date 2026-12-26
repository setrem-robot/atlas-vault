---
title: "Orquestrador — regras e barramento"
tipo: modulo
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - modulo
---

# Orquestrador — regras e barramento

> [!danger] Não liga com a `main` atual (`f9f9874`)
> Os cinco serviços caem ao iniciar: a biblioteca MQTT recebe um argumento com nome errado (CO-01, reproduzido em 26/12/2026). Correção em branch, sem aprovação. **Não atualizar o orquestrador no Pi:** derrubaria a telemetria, a única peça do corpo no ar.

## Os cinco serviços do Pi

| Serviço | Faz | No Pi (12/09) |
|---|---|---|
| `orquestrador` | Roteia comandos e espelha telemetria | não |
| `motores` | Aciona os motores | não |
| `gps` | Lê a posição | não |
| `wifi` | Troca a rede | não |
| `telemetria` | Publica a saúde do Pi a cada 30 s | sim |

O pacote `pi/services/orquestrador` recebe comandos, publica ordens de domínio e espelha quatro fontes de estado para telemetria. A biblioteca `_common` centraliza tópicos e o cliente MQTT.

## Peças principais

- `roteador.py`: lógica pura `rotear(dict) → lista de (tópico, payload)`.
- `ComandoRoteavel`: classe abstrata das regras; subclasses Motor, Voz, ParadaEmergencia, Rota e Wifi.
- `_ROTAS`: tabela de despacho por `tipo`; o formato compacto `cmd` é normalizado antes.
- `main.py`: integra essa lógica ao MQTT e espelha os tópicos selecionados.
- `_common/src/roboCommon/topics.py`: nomes canônicos. `mqttClient.py`: publicação/assinatura, reconexão e heartbeat.

## Contrato efetivo

Direções: F frente, B trás, L esquerda, R direita, S parar. A intensidade padrão é 60. A forma contínua usa `acao=mover`, `linear` e `angular` entre -1 e 1. Cada eixo ausente vira zero individualmente; um eixo válido ainda pode mover o robô. Não assumir que qualquer mensagem incompleta implica parada total.

O roteador de rota valida mensagens individuais, mas não armazena nem executa o percurso. Voz e rota têm tópicos de saída sem consumidor funcional encontrado para falar/navegar. O Wi-Fi é encaminhado para validação e aplicação no serviço próprio.

Os testes presentes cobrem regras de despacho e normalização. Testes em 26/12: motores 52, telemetria 33, orquestrador 30, wifi 16, todos passaram; `gps` e `_common` não têm teste. A auditoria achou 24 pontos novos: [[wiki/planejamento/prioridades#Corpo (CO)|Prioridades do corpo]].

[[wiki/api/contrato-mqtt]] · [[wiki/decisoes/registro]] · [[wiki/modulos/motores]].

## Fontes e conferência

- [orquestrador/pi/services/orquestrador/src/orquestrador/roteador.py](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/services/orquestrador/src/orquestrador/roteador.py)
- [orquestrador/pi/services/orquestrador/src/orquestrador/main.py](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/services/orquestrador/src/orquestrador/main.py)
- [orquestrador/pi/services/_common/src/roboCommon/mqttClient.py](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/services/_common/src/roboCommon/mqttClient.py)

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
