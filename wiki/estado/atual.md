---
title: "Estado atual — o que funciona hoje"
tipo: estado
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - estado
---

# Estado atual

Atualizado: **2026-12-26** · [[INICIO|Início]] · [[wiki/planejamento/prioridades|Próximas tarefas]]

> [!summary] Em uma frase
> O robô conversa e, ligado, manda a saúde do Pi para a nuvem. **Ainda não anda.** Em 26/12 a equipe auditou o código e começou a corrigir em branches locais: **nada disso foi aprovado, homologado nem publicado.**

## O que está no ar hoje

"No ar" é o que foi visto funcionando, com a data da última conferência. Em 26/12 ninguém acessou o Pi, a VM nem o broker.

| Peça | Situação | Conferido em | Fonte |
|---|---|---|---|
| Pi 5 | Desligado na última verificação (fora do Tailscale desde ~22/11) | 04/12 | [[wiki/historico/registro-de-trabalho#2026-12-04 (noite) — Telemetria da conversa, app 1.3.0 e mapa corrigido\|registro de 04/12]] |
| Face, voz, conversa e ponte BLE | Instaladas; a versão com telemetria de escuta e IA **não** está no Pi | 22/11 | [[wiki/historico/registro-de-trabalho#2026-11-22 (noite) — Fim do treino, respostas sem modelo e Pi enxuto\|registro de 22/11]] |
| IA | `atlas-qwen-r2`, só local: 64/72 na prova, 48/56 na bateria de conversas. O corretor aceita algumas respostas erradas (IA-05): ler como indicação | 22/11 | mesmo registro |
| Escuta | `vosk-pt-atlas`: 79% de frases certas no Pi, com áudio de teste. Voz humana no campus **não validada** | 22/11 | [[wiki/modulos/roboteye]] |
| Serviço `telemetria` (saúde do Pi) | Instalado; publica a cada 30 s quando o Pi está ligado | 02/10 | [[wiki/historico/registro-de-trabalho\|registro de 02/10]] |
| Roteador, motores, GPS e Wi-Fi | **Não instalados.** Por isso o robô não anda | 12/09 | `orquestrador/MAPA-COMUNICACAO.md` §0 |
| Nuvem (broker, banco, API, site) | Na VM do LARCC desde 02/10 | 02/10 | [[wiki/modulos/nuvem]] |
| Site | No ar com o tema verde antigo; o ciano está no repositório e não foi publicado | 05/12 | [[wiki/historico/registro-de-trabalho#2026-12-05 — Véspera da apresentação: gráficos de evolução e dados do passado\|registro de 05/12]] |
| App | 1.3.0+18 com patch OTA 2 | 05/12 | mesmo registro |

## Versões do código

| Repositório | `main` em 26/12 | Observação |
|---|---|---|
| app | `0b418e3` | Publicada nos celulares por OTA |
| orquestrador | `f9f9874` | **Os serviços do Pi não ligam com esta versão** (CO-01). Não atualizar a telemetria do Pi antes da correção |
| RobotEye | `78c8b96` | `main` = `producao`; não instalada no Pi |

`main` e `producao` não provam o que está instalado. Ver [[wiki/estado/git-local-e-remoto]].

## Auditoria e correções de 26/12

Cinco frentes: app, corpo, nuvem, IA e voz/rosto. Todas entregaram relatório.

| Etapa | Situação em 26/12, 16:55 |
|---|---|
| Auditado | app, corpo, nuvem, voz/rosto e IA: 121 achados novos, além dos 16 da revisão de setembro |
| Corrigido em branch | Parte da nuvem, da voz/rosto e do corpo, em `equipe/*`, só neste PC |
| Aprovado pela validação de código | Nada |
| Homologado em software | Nada |
| Publicado | Nada |
| Validado no robô | Nada |

A lista, com IDs e commits, está em [[wiki/planejamento/prioridades]]. O registro está em [[wiki/historico/registro-de-trabalho#2026-12-26 — Auditoria das cinco frentes e primeiras correções em branch|26/12]].

Testes que passaram na `main` durante a auditoria: RobotEye 1097; corpo 131; API 40. O app não teve teste executado. Esses números não provam que o corpo liga: nenhum teste criava o cliente MQTT, e foi assim que CO-01 passou.

## O que falta para andar

1. Corrigir e homologar CO-01, CO-02, CO-03, AT-01 e AT-04.
2. Corrigir a instalação no Pi (CO-04 e CO-05).
3. Instalar só `orquestrador` e `motores`.
4. Conferir na bancada: tipo de motor, corrente do driver, terra comum e pinos.
5. Ensaiar com as rodas no ar, em velocidade baixa. Protocolo em [[wiki/planejamento/validacao]].

Fonte: relatório do corpo, 26/12.

## Outras pendências

- **Bateria:** contrato, banco e telas existem; não há sensor que publique.
- **Rota segura:** o app desenha e envia; ninguém no robô a segue.
- **Mecânica:** estado físico, medidas e alimentação a confirmar. Ver [[wiki/hardware/especificacoes]].
- **Pi:** quando ligar e o dono pedir, instalar a telemetria de escuta e IA.
- **Site ciano:** copiar `site/` para o servidor.
- **PRs do Dependabot:** app #20 a #24 e orquestrador #27 e #29 a #32 seguem abertos. Nenhum tem teste automático, e mesclar no app publica nos celulares.
- **GPS:** o módulo não emitia dados em 21/09; suspeita de falta de energia. Ver [[wiki/modulos/gps]].

## Ainda não confirmado

Versão implantada na VM; configuração em uso do broker, do TLS e do firewall; motores e GPS físicos; carga; backup e restauração do banco.

## Antes disso

O dia a dia até 05/12 está no [[wiki/historico/registro-de-trabalho|registro de trabalho]]. A base da revisão de setembro está em [[wiki/revisoes/2026-09-09-revisao-tecnica]], e as medidas do Pi de 09/09 em [[wiki/revisoes/2026-09-09-escuta-vosk-hardware]].
