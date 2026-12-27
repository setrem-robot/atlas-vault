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
> O robô conversa e, ligado, manda a saúde do Pi para a nuvem. **Ainda não anda.** Em 26/12 a equipe corrigiu boa parte do código em branches locais, aprovadas pelos validadores. Corpo, nuvem, cara e IA foram homologados em software. **Nada foi enviado, publicado nem testado no robô.**

## O que está no ar hoje

"No ar" é o que foi visto funcionando, com a data da última conferência. Em 26/12, às 22h, o Pi foi conferido só em leitura; a VM, não.

| Peça | Situação | Conferido em | Fonte |
|---|---|---|---|
| Pi 5 | Ligado e estável: 42 a 67 °C (mediana 60), sem queda de tensão, 5,7 GB de memória livres, 36% do cartão em uso | 26/12 | [[wiki/historico/registro-de-trabalho#2026-12-26 (22h) — Pi conferido, só leitura\|registro de 26/12, 22h]] |
| Face, voz, conversa e ponte BLE | Na versão `78c8b96`, com a telemetria de escuta e IA: o Pi se atualizou sozinho ao ligar. **Sem placa de som USB: não ouve nem fala** | 26/12 | mesmo registro |
| IA | `atlas-qwen-r2`, só local: 64/72 na prova, 48/56 na bateria de conversas. O corretor aceita algumas respostas erradas (IA-05): ler como indicação | 22/11 | mesmo registro |
| Escuta | `vosk-pt-atlas`: 79% de frases certas no Pi, com áudio de teste. Voz humana no campus **não validada** | 22/11 | [[wiki/modulos/roboteye]] |
| Serviço `telemetria` (saúde do Pi) | Publica a cada 30 s no broker do Pi, com o código de setembro (`ad9b24d`). **A ponte com a nuvem está fora**: as mensagens ficam guardadas no Pi | 26/12 | mesmo registro |
| Roteador, motores, GPS e Wi-Fi | **Não instalados.** Por isso o robô não anda | 12/09 | `orquestrador/MAPA-COMUNICACAO.md` §0 |
| Nuvem (broker, banco, API, site) | Na VM do LARCC desde 02/10 | 02/10 | [[wiki/modulos/nuvem]] |
| Site | No ar com o tema verde antigo; o ciano está no repositório e não foi publicado | 05/12 | [[wiki/historico/registro-de-trabalho#2026-12-05 — Véspera da apresentação: gráficos de evolução e dados do passado\|registro de 05/12]] |
| App | 1.3.0+18 com patch OTA 2 | 05/12 | mesmo registro |

## Versões do código

| Repositório | `main` em 26/12 | Observação |
|---|---|---|
| app | `0b418e3` | Publicada nos celulares por OTA |
| orquestrador | `f9f9874` | **Os serviços do Pi não ligam com esta versão** (CO-01). A correção está só em branch: não atualizar a telemetria do Pi com esta versão |
| RobotEye | `78c8b96` | `main` = `producao`; **instalada no Pi** desde 26/12 |

`main` e `producao` não provam o que está instalado. Ver [[wiki/estado/git-local-e-remoto]].

## Auditoria e correções de 26/12

Cinco frentes: app, corpo, nuvem, IA e voz/rosto. Todas entregaram relatório.

| Etapa | Situação em 26/12, 21:10 |
|---|---|
| Auditado | 121 achados novos, além dos 16 da revisão de setembro |
| Corrigido em branch | 97 dos 137; 40 pendentes, contando os parciais |
| Aprovado pelos validadores | Todas as branches `equipe/*` |
| Homologado em software | Corpo, nuvem, cara e IA. O app, não |
| Publicado | Nada |
| Validado no robô | Nada |

| Branch | Commit | Situação |
|---|---|---|
| `equipe/corpo` | `7c39f05` | Homologada em software |
| `equipe/nuvem` | `131f05b` | Homologada em software |
| `equipe/cara` | `0ad2be3` | Homologada em software, junto com a IA |
| `equipe/ia` | `68da37d` | Homologada em software, junto com a cara |
| `equipe/app` | `ae9a7a9` | Aprovada: 149 testes. Fora do roteiro, que usa um celular simulado |

A homologação teve duas rodadas completas e iguais: 43 verificações OK e 0 falhas em cada uma (roteiro `8a62015`). Limites:

- Provou só a instalação do zero. Atualizar o Pi e a VM que já estão em uso não foi provado.
- Bluetooth, motor e celular foram simulados. O modelo de IA não foi rodado.
- As 5000 mensagens guardadas durante a queda da nuvem chegaram, em 129 s. Na VM o ritmo pode ser outro.

Fonte: relatórios internos de homologação e de validação de código, 26/12.

A lista, com IDs e commits, está em [[wiki/planejamento/prioridades]]. O registro está em [[wiki/historico/registro-de-trabalho#2026-12-26 (noite) — Branches aprovadas e homologação em software|26/12, noite]].

Testes que passaram na `main` durante a auditoria: RobotEye 1097; corpo 131; API 40. O app passou depois, com 71. Esses números não provam que o corpo liga: nenhum teste criava o cliente MQTT, e foi assim que CO-01 passou.

## O que falta para andar

1. Publicar, com autorização do dono, as correções de CO-01 a CO-05, AT-01 e AT-04. Estão só em branch.
2. Ensaiar a atualização no Pi que já está em uso.
3. Instalar só `orquestrador` e `motores`.
4. Conferir na bancada: tipo de motor, corrente do driver, terra comum e pinos.
5. Ensaiar com as rodas no ar, em velocidade baixa. Protocolo em [[wiki/planejamento/validacao]].

Fonte: relatórios do corpo e da homologação, 26/12.

## Outras pendências

- **Bateria:** contrato, banco e telas existem; não há sensor que publique.
- **Rota segura:** o app desenha e envia; ninguém no robô a segue.
- **Mecânica:** estado físico, medidas e alimentação a confirmar. Ver [[wiki/hardware/especificacoes]].
- **Pi:** religar a placa de som USB e a ligação com a nuvem.
- **Site ciano:** copiar `site/` para o servidor.
- **PRs do Dependabot:** app #20 a #24 e orquestrador #27 e #29 a #32 seguem abertos. Nenhum tem teste automático, e mesclar no app publica nos celulares.
- **GPS:** o módulo não emitia dados em 21/09; suspeita de falta de energia. Ver [[wiki/modulos/gps]].

## Ainda não confirmado

Versão implantada na VM; configuração em uso do broker, do TLS e do firewall; motores e GPS físicos; carga; backup e restauração do banco.

## Antes disso

O dia a dia até 05/12 está no [[wiki/historico/registro-de-trabalho|registro de trabalho]]. A base da revisão de setembro está em [[wiki/revisoes/2026-09-09-revisao-tecnica]], e as medidas do Pi de 09/09 em [[wiki/revisoes/2026-09-09-escuta-vosk-hardware]].
