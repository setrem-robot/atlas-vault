---
title: "Decisões — por que o projeto é assim"
tipo: decisao
estado_documental: revisado
atualizado: 2026-11-22
tags:
  - atlas
  - decisao
---

# Decisões — por que o projeto é assim

Em 26/12/2026 foram conferidos os estados de DEC-01, DEC-07 e DEC-09.

| ID | Decisão | Estado | Motivo / consequência |
|---|---|---|---|
| DEC-01 | Raspberry Pi como único computador/controlador principal, retirando a ponte ESP32 | Implementada no código: BLE no Pi e ESP32 removido em 14/09/2026 (`aab4f69`); falta o ensaio físico | Menos uma placa e uma serial no caminho de comando |
| DEC-02 | Preservar NUS/JSON e tópico de entrada ao trocar transporte | Implementada no código | App e serviços mantêm contrato apesar de mudar a ponte |
| DEC-03 | Mensagens MQTT entre componentes | Implementada | Serviços separados por responsabilidade |
| DEC-04 | API de leitura separada da ingestão | Implementada | Aplicativo consulta dados sem acesso direto ao banco |
| DEC-05 | Movimento precisa ser renovado; silêncio dispara parada | Implementada, pendente de validação física atual | Tratar perda de comunicação sem depender do último `S` |
| DEC-06 | Cinemática separada do hardware, com simulação | Implementada | Permitir desenvolvimento e testes sem robô |
| DEC-07 | IA/voz de rede com alternativa local configurável | Código implementado; desde 22/11 o robô usa só o modelo local | Continuar interagindo sem rede, com diferenças de qualidade |
| DEC-08 | Vosk como padrão de escuta | Implantada em `producao` `43a6fe0` e medida no Pi; precisão com voz humana pendente | Reconhecer durante a fala corta 1,7–2,3 s de silêncio depois da pergunta. Custa precisão; trocar de volta é uma variável. Ver [[wiki/revisoes/2026-09-09-escuta-vosk-hardware]] |
| DEC-09 | Um único broker local | No Pi roda o Mosquitto do apt (12/09); a receita do repositório ainda tem defeito (CO-05) | Evitar conflito apt/Docker na porta 1883 |
| DEC-10 | Rota planejada sem assumir navegação pronta | Estado atual documentado | Não confundir envio de pontos com execução autônoma |
| DEC-11 | Separar evidência histórica, código, implantação e proposta | Adotada neste vault | Manter narrativa verificável e atualizável |
| DEC-12 | Nuvem hospedada na VM do LARCC, Pi alcançando-a por Tailscale | Implantada em 02/10/2026 | Tirar a nuvem do servidor doméstico; telemetria sobe de qualquer rede sem expor MQTT à internet. Ver [[wiki/historico/registro-de-trabalho]] |
| DEC-13 | LLM local treinado (LoRA sobre Qwen2.5-1.5B), treino só no PC e troca no Pi condicionada à prova | Implantada em 22/11/2026 (`atlas-qwen-r2`) | Modelo genérico de 1 B misturava fatos; o treinado acerta 64/72 contra 42/72 do base. O Pi não treina; um modelo novo só entra se ganhar na prova e mantiver mediana ≤ 2,5 s. Ver [[wiki/historico/registro-de-trabalho#2026-11-22 — LLM treinado (atlas-qwen), rodadas automáticas e face com humor\|registro de 22/11]] |
| DEC-14 | Encerrar o treino do LLM no platô e corrigir o resto no código | Implantada em 22/11/2026 (noite) | r2 64, r3 64, r4 62 com quase o dobro de exemplos: mais rodadas não melhoram o modelo de 1,5 B. Contas, xingamento e laço de repetição saem do modelo para regras em `core/`; a medida passa a ser a bateria de conversas. Ver [[wiki/historico/registro-de-trabalho#2026-11-22 (noite) — Fim do treino, respostas sem modelo e Pi enxuto\|registro de 22/11 (noite)]] |

O motivo de uma decisão implementada foi extraído das fontes quando descrito. Não foi atribuída autoria individual a decisões coletivas sem evidência. Para novas decisões, usar [[modelos/Decisao]] com alternativas, impactos, fonte e status.

DEC-01 não estabelece que o banco ou toda IA precisam rodar exclusivamente no Pi: o objetivo explicitado foi retirar o ESP32 da eletrônica embarcada. Ver [[wiki/planejamento/onde-queremos-ir]].

## Fontes e conferência

- [RobotEye/src/roboteye/ble/nus.py](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/src/roboteye/ble/nus.py)
- [orquestrador/README.md](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/README.md)
- [orquestrador/pi/services/motores/src/motores/main.py](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/services/motores/src/motores/main.py)
- [[wiki/diario/2026-09-09]]

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
