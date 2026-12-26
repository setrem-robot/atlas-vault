---
title: "Nuvem — da mensagem à informação"
tipo: modulo
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - modulo
---

# Nuvem — da mensagem à informação

## Componentes encontrados

| Componente | Local em `orquestrador` | Função |
|---|---|---|
| Mosquitto remoto | `cloud/mosquitto` | Receber telemetria com autenticação |
| Ingestor | `cloud/ingestor/main.py` | Assinar MQTT e inserir registros |
| TimescaleDB | `cloud/timescaledb/init` | Armazenar payloads e tempo |
| FastAPI | `cloud/api/app` | Consultas de leitura, acesso e respostas |
| Caddy | `cloud/caddy/Caddyfile` | Servir o site e encaminhar `/api` à API |
| Cloudflared | `cloud/cloudflared` | Túnel HTTPS, no perfil `tunel` |
| Ambiente local | `cloud/compose.local.yml`, `cloud/scripts` | Execução de desenvolvimento e simulação |
| Site | `site/` | Apresentação, painel público e console com token. Ver [[wiki/site-e-painel]] |

O Compose tem seis serviços: mosquitto, timescaledb, ingestor, api, caddy e cloudflared. O modo local combina a definição principal com um override. Desde 02/10/2026 a nuvem roda na VM do LARCC, e o Pi chega a ela por VPN (DEC-12). Código conferido em 26/12/2026 (`f9f9874`); a VM não foi acessada.

## Confiabilidade encontrada

A bridge é somente de saída para `robo/telemetria/#`, com QoS 1 e sessão persistente. A configuração local de exemplo prevê 100.000 mensagens e 32 MiB de fila. A duração suportada depende do volume e tamanho das mensagens; não há garantia geral de “14 horas sem perda”.

O ingestor reconecta ao banco e tenta gravar um registro até duas vezes. Se ambas as tentativas falham, registra descarte. Uma mensagem malformada pode derrubar o serviço (NUV-06, corrigido em branch). O esquema não tem identificador único de evento, e QoS 1 pode reenviar mensagens. A fila do broker não equivale a persistência garantida no banco, e hoje se perde numa queda de energia (CO-07).

## Dados de demonstração

`roboFalso.py` publica ao vivo pelo broker; `publicarHistorico.py` publica uma janela do passado; `semearDemonstracao.py` grava direto no banco; `telemetriaFalsa.py` gera os valores. Tudo leva `"demo": true`, mas o site ainda não mostra essa marca no trajeto e no resumo (NUV-04, corrigido em branch). Esses recursos permitem testar telas e integração, mas não demonstram GPS montado, bateria sensoriada ou motor em movimento.

Como ligar e conferir: [[wiki/configuracao/operacao-nuvem]].

## Próximas melhorias

Medir atraso, perdas/duplicatas, reconexão, origem real/simulada e crescimento do banco. Definir retenção e backup/restauração (não há nenhum no repositório) e tornar as telas explícitas quando os dados estiverem atrasados. [[wiki/api/contratos]] e [[wiki/planejamento/prioridades#Nuvem e site (NUV)|Prioridades da nuvem]].

## Fontes e conferência

- [orquestrador/cloud/docker-compose.yml](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/cloud/docker-compose.yml)
- [orquestrador/cloud/ingestor/main.py](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/cloud/ingestor/main.py)
- [orquestrador/pi/mosquitto/apt/robo.conf.example](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/mosquitto/apt/robo.conf.example)
- [orquestrador/cloud/timescaledb/init/01_schema.sql](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/cloud/timescaledb/init/01_schema.sql)

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
