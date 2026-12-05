---
title: "Estado atual — o que funciona hoje"
tipo: estado
estado_documental: revisado
atualizado: 2026-12-05
tags:
  - atlas
  - estado
---

# Estado atual

Atualizado: **2026-12-05** · [[INICIO|Início]] · [[wiki/planejamento/prioridades|Próximas tarefas]]

> [!todo] Ponto de partida (05/12, dia da apresentação)
> Tudo está na `main` (RobotEye `main` = `producao` `78c8b96`; app `0b418e3` com patch OTA 2; orquestrador `f9f9874`). Material da apresentação em `N:\Projetos\SetremRobot\apresentacao` (NAS, espelhado em `D:\Projetos` pelo Syncthing): `ROTEIRO-15MIN.md` e `RESUMO-PARA-AMANHA.md`. Pendências, por ordem:
> 1. **Pi desligado**: instalar a telemetria de escuta/IA (`git pull --ff-only` + reiniciar o `roboteye`) quando ligar.
> 2. **Senha do broker da VM** fora deste PC: o `orquestrador/cloud/.env` local tem `MQTT_USERNAME`/`MQTT_PASSWORD` vazios (`Not authorized`), e a chave SSH do PC não entra como `atlas@100.118.95.115`. Com ela, `cloud/scripts/publicarHistorico.py` publica dados `demo` de um período passado.
> 3. **Site no ar ainda verde**: o tema ciano está no repositório; falta copiar `site/` para o servidor (sem acesso daqui).
> 4. PRs do Dependabot (app #20–24, orquestrador #27, #29–32) adiados para depois da apresentação.
> Detalhes: [[wiki/historico/registro-de-trabalho#2026-12-05 — Véspera da apresentação: gráficos de evolução e dados do passado|registro de 05/12]].

> [!info] Telemetria da conversa e app 1.3.0 (04/12, noite)
> - **Escuta e IA viram telemetria.** A cara publica `robo/telemetria/escuta` (aceita, palavras, ms, modelo) e `robo/telemetria/ia` (modelo, origem, tempo até falar, tempo total). Só números, **nunca o texto falado**. Ingestor e API já aceitavam qualquer tipo. Código em `producao` ([atlas_ai_v2 #43](https://github.com/setrem-robot/atlas_ai_v2/pull/43)), **ainda não instalado no Pi**: o robô estava desligado (fora do Tailscale desde ~22/11). Instalar: `git pull --ff-only` no Pi e reiniciar o `roboteye`.
> - **App 1.3.0+18** ([release](https://github.com/setrem-robot/aplicativo/releases/tag/v1.3.0%2B18)): cartões Escuta e IA no "Agora", três gráficos novos no Histórico, resumo nos Eventos. Tudo em ciano (o verde de estado saiu na 1.2.10). Correção do eixo do gráfico vai por patch OTA.
> - **Ícone** com os olhos ciano em tudo: app, web, desktop, organização no GitHub, site.
> - Mapa do vault corrigido: a telemetria sobe pela bridge a partir do serviço `telemetria`, não pelo `orquestrador` (que segue não instalado). Ver [[wiki/historico/registro-de-trabalho#2026-12-04 (noite) — Telemetria da conversa, app 1.3.0 e mapa corrigido|registro de 04/12]].

> [!success] IA do robô fechada (22/11, noite)
> O LLM do Pi é o **`atlas-qwen-r2`**, definitivo do ciclo: Qwen2.5-1.5B-Instruct
> ajustado por LoRA no PC, q4_K_M no Ollama do Pi 5, **só local** (sem IA de rede
> configurada). Prova de 72 perguntas: **64/72**; r3 empatou (64) e r4 caiu (62),
> então o **treino foi encerrado** por platô. O que o modelo erra agora é tratado
> no código: contas (`core/contas.py`), xingamento (`core/braveza.py`) e laço de
> repetição (`core/text.py`). **Bateria de 56 conversas** (`scripts/treino/bateria.py`):
> 46 → **48/56**; contexto por pronome 11/12. Pi enxuto: só o `atlas-qwen-r2` no
> Ollama, disco de 76% → 43%. Escuta `vosk-pt-atlas` (79% de frases certas). Ver
> [[wiki/historico/registro-de-trabalho#2026-11-22 (noite) — Fim do treino, respostas sem modelo e Pi enxuto|registro de 22/11 (noite)]].

> [!summary] Onde estamos
> Revisão de arquitetura, caminhos críticos e testes concluída (09/09–11/09). Em **20–21/09**, corrigidos no robô a **voz** (que não saía) e a **ponte BLE** (em crash-loop) — os dois eram regressões da conversão camelCase em nomes de bibliotecas; implantados e verificados no Pi. Adicionado o **switch IA local/nuvem** no app (RobotEye + app + contrato). App teve **release nova `1.2.4+11`** porque o patch OTA estava quebrado desde 16/09. Detalhes em [[wiki/historico/registro-de-trabalho#2026-09-21 — Conserto da voz e da ponte BLE, switch IA local/nuvem no app|Registro de 21/09]].

> [!tip] Pronto para a banca (16/10) — histórico; o modelo `gemma3:1b` saiu do Pi em 22/11
> A Atlas está configurada para demonstração por **chat de texto** na página web
> (`:8080`, caixa "Conversar"): digita-se e ela **responde falando**, com
> conhecimento sobre a SETREM. Tudo **local e confiável**: modelo `gemma3:1b` no
> Pi, persona directiva `atlasdemo`, voz local `dii` (a `francisca`/edge está com
> 403 da Microsoft), microfone desligado. Aquecer ~1 min antes (fria ~40 s, quente
> ~6–8 s). A "IA nuvem" depende de um Ollama na rede (hoje off) — fica nos slides.
> Detalhes em [[wiki/historico/registro-de-trabalho#2026-10-16 — Preparação do robô para a banca (Interdisciplinar IV)|registro de 16/10]] e [[wiki/modulos/roboteye]].

> [!check] Corrigido e no ar em 20–21/09 (verificado por SSH)
> - **Voz volta a falar.** `miniaudio.decode`/`PiperVoice.load` e atributos do chunk do Piper tinham nomes camelCase; edge (francisca) e Piper falhavam juntos → robô mudo. `falando: Oi oi, acordei!` sem erro após o conserto.
> - **Ponte BLE conecta.** `mqtt.Client(client_id=…)` restaurado (era `clientId`); `roboteye-ble.service` deixou o crash-loop e publica em `robo/comando/entrada`.
> - **Vosk sempre esteve certo** — a confusão era ouvido (Vosk) × voz (Piper).
> - **Switch IA local/nuvem** funcionando ponta a ponta (app → BLE → broker → face troca o LLM). Ver [[wiki/modulos/roboteye]] e [[wiki/modulos/aplicativo]].

## Base da revisão

| Componente | Commit revisado | Observação |
|---|---|---|
| IA | `e1b26d78f1f9b5ccb1f33c122203d791fa20ad44` | Cópia publicada separada; não atualizou RobotEye local |
| Orquestrador | `98ee681498e05426ff47041ae7f8e7ec97d0ffaf` | Local conferido com GitHub na revisão |
| App | `44d500160ecf13d7d1db2a4fe0c54052d352c0aa` | Local conferido com GitHub na revisão |

RobotEye local estava em `43a6fe0`, branch `producao` na coleta existente. Conferir novamente antes de corrigir. [[wiki/estado/git-local-e-remoto|Como atualizar o retrato Git]].

## Conclusão

Base modular favorável; confiabilidade e isolamento de múltiplos robôs precisam evoluir. Principais bloqueios: corrida movimento/STOP, conninfo inválido, I/O bloqueante, validade de comandos e garantia de entrega de telemetria.

## Evidências

- Orquestrador/API: 135 testes e 14 subtestes passaram.
- App: 32 testes passaram.
- IA: 781 testes na suíte; um teste de FPS falhou e passou isoladamente.
- Reproduções confirmaram corrida de STOP, erro de conninfo, bloqueio do event loop, fila offline MQTT, senha fictícia em logs e comparação incompatível de datas.

[[wiki/revisoes/2026-09-09-revisao-tecnica|Detalhes e limites]]. Esses testes não comprovam segurança física ou capacidade máxima.

## Implantado e conferido no robô em 09/09

Conferido por SSH, depois da revisão acima:

| | |
|---|---|
| RobotEye no Pi | `producao` `43a6fe0`, serviço `active` |
| Escuta | Vosk, microfone abrindo, vigia de captura sem disparar |
| CPU do serviço | 37,6 % · temperatura 54,3 °C · `throttled=0x0` |
| Serviços do `orquestrador` | 09/09: nenhum. **11/09: `telemetria` instalado e `active`** — publica a saúde do Pi; gps/motores/orquestrador seguem sem instalar (robô ainda sem andar) |
| Telemetria na nuvem (11/09) | Bridge Mosquitto Pi → `.150` no ar; `tipo=sistema` chega ao banco e à API pública. Ver [[wiki/historico/registro-de-trabalho]] |

Detalhes e limites em [[wiki/revisoes/2026-09-09-escuta-vosk-hardware]]. Precisão da escuta com voz humana continua **não validada**.

## Ainda não confirmado nesta revisão

Versões implantadas na VM; serviços do `orquestrador` instalados; configuração efetiva de broker, TLS e firewall; motores/GPS físicos; teste de carga; backup/restauração.

## Documentação local

Na inspeção, o vault tinha `.git`, mas nenhum commit nem remoto. Arquivos locais não equivalem a backup remoto. Esta organização não publicou nem criou commits. Os três repositórios receberam apenas instruções de navegação documental.
