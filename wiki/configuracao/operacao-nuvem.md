---
title: "Operação da nuvem"
tipo: configuracao
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - nuvem
---

# Operação da nuvem

A nuvem recebe a telemetria do Pi, guarda no banco e serve o app e o site. Desde 02/10/2026 roda na VM do LARCC, em Docker Compose, e o Pi chega a ela por VPN.

Conferido no código em 26/12/2026 (orquestrador `f9f9874`); **a VM não foi acessada**. Endereço, usuário e pasta do servidor não ficam aqui, porque este vault é público: peça a quem administra a VM.

## As seis peças

| Serviço | Faz | Quem alcança |
|---|---|---|
| `mosquitto` | Recebe a telemetria do Pi, com senha | Porta 1883 da VM |
| `ingestor` | Grava cada mensagem no banco | Só interno |
| `timescaledb` | Guarda o histórico | Só a própria VM |
| `api` | Lê o histórico; nunca escreve | Só interno, atrás do Caddy |
| `caddy` | Serve o site e encaminha `/api` | Só a própria VM, porta 8088 |
| `cloudflared` | Publica o Caddy na internet, sem abrir porta | Perfil `tunel` |

Endereço público: `https://atlas.kerlonr.com.br` (API em `/api`). O que cada página mostra está em [[wiki/site-e-painel]].

## Comandos

Na pasta da pilha, dentro da VM:

```bash
docker compose --profile tunel up -d     # sobe tudo
docker compose ps                        # situação de cada peça
docker compose logs --tail 80 ingestor   # chegou telemetria?
curl http://127.0.0.1:8088/api/saude     # API e banco
```

Sem `--profile tunel`, tudo sobe menos o túnel.

## Cuidados

- **Nunca** usar `down -v` nem `ambiente-local.sh --zerar` na VM: apagam o histórico (NUV-18).
- Senhas, token da API e credenciais do túnel ficam só na VM, fora do Git.
- O repositório não tem backup do banco (AT-16). Fazer um antes de mexer.
- O site é publicado à parte, com `scripts/publicar-site.sh`. Ler antes o aviso NUV-15.
- A VM pode ter versão anterior à do repositório. Conferir e registrar o commit antes de atualizar.

## Ligar o app

Nos ajustes do app: o endereço da API acima e o token, que se pede a quem administra a VM.

## Fontes

- `orquestrador/cloud/docker-compose.yml`, `cloud/caddy/Caddyfile` e `docs/setup-cloud.md`
- [[wiki/historico/registro-de-trabalho|Registro de 02/10]], a mudança para o LARCC
- Nota antiga, arquivada: [[wiki/historico/servidor-150]]
- Defeitos conhecidos: [[wiki/planejamento/prioridades#Nuvem e site (NUV)|Prioridades da nuvem]]
