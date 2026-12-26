---
title: "Operação — por onde começar"
tipo: operacao
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - operacao
---

# Operação — por onde começar

Esta página organiza os caminhos já presentes nos repositórios. Conferida com o código em 26/12/2026, sem instalar nada.

> [!danger] Não rodar `pi/scripts/install.sh` nem atualizar o orquestrador no Pi
> Com a `main` de 26/12 (`f9f9874`) os serviços do corpo não ligam (CO-01), o instalador falha no Pi e sobrescreve o serviço de telemetria que funciona (CO-04), e a receita do Mosquitto impede o broker de subir (CO-05). Esperar a correção ser aprovada e homologada. Ver [[wiki/planejamento/prioridades]].

## Ambientes e portas declaradas

| Ambiente | Ferramentas/componentes | Porta/configuração |
|---|---|---|
| Celular | App Flutter e BLE | NUS; API configurada no app |
| Raspberry Pi | Python, systemd, BlueZ, Mosquitto, áudio/vídeo e serviços | MQTT local 1883; painel RobotEye 8080 |
| IA local ou de rede | Ollama | 11434 por padrão |
| Nuvem/local Docker | Mosquitto, ingestor, TimescaleDB, API, Caddy e túnel | MQTT 1883; PostgreSQL 5432 só no próprio host; site e API pelo Caddy em 8088 (`/api`) |
| Site de desenvolvimento | `scripts/preview-site.py` | Ver o README do site |

## Pi e retirada do ESP32

1. Conferir inventário físico, SO, áudio e display.
2. Conferir os instaladores do RobotEye e do orquestrador, suas paths e unidades systemd.
3. Escolher **um broker MQTT local**. A configuração apt já está documentada em `pi/mosquitto/apt/robo.conf.example`; evitar o conflito com o Compose do Pi.
4. Conferir `roboteye`, `roboteye-ble` e `robo-telemetria`, os que estão no Pi (12/09). `robo-orquestrador`, `robo-motores`, `robo-gps` e `robo-wifi` ainda não foram instalados.
5. Fazer o ensaio de direção sem ESP32 (a placa saiu do código em 14/09).

O repositório da interface fornece `setup-raspberry-pi.sh`; `--service`, `--bluetooth-app`, `--escuta` e `--branch` fazem parte do fluxo documentado. Antes de instalar, ler os arquivos da versão que será usada. Uma atualização do RobotEye não atualiza automaticamente todos os demais repositórios.

## Desenvolvimento sem hardware

[[wiki/configuracao/ambiente-local]] descreve a nuvem local e simulação. Para o app, executar `flutter pub get`, `flutter analyze` e `flutter test` em `app`. Para RobotEye, usar o setup da plataforma e seu ambiente virtual, sem confundir o ambiente ARM do robô com o Windows.

## Configuração sensível

Os exemplos versionados indicam os nomes necessários: `.env.example` do RobotEye, `cloud/.env.example`, `cloud/.env.local.example`, `bridge.conf.example` e `android/key.properties.example`. O vault documenta finalidade e localização, sem guardar valores reais.

Registrar SHA instalado e configuração relevante **sem credenciais** em cada experimento. [[wiki/estado/git-local-e-remoto]] explica a diferença entre publicado e implantado.

## Fontes e conferência

- [orquestrador/docs/setup-pi.md](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/docs/setup-pi.md)
- [orquestrador/docs/setup-cloud.md](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/docs/setup-cloud.md)
- [RobotEye/scripts/setup-raspberry-pi.sh](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/scripts/setup-raspberry-pi.sh)
- [RobotEye/scripts/roboteye-update.service](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/scripts/roboteye-update.service)
- [orquestrador/pi/mosquitto/apt/robo.conf.example](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/mosquitto/apt/robo.conf.example)

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
