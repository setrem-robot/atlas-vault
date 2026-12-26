---
title: "Diagnóstico — descobrir em que etapa falhou"
tipo: operacao
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - operacao
---

# Diagnóstico — descobrir em que etapa falhou

| Sintoma | Verificar primeiro | Evidência a registrar |
|---|---|---|
| App não encontra Atlas | Serviço BLE, adaptador, UUID NUS e anúncio | Log de `roboteye-ble`, aparelho e versão |
| Conecta mas não move | **Esperado hoje:** roteador e motores não estão instalados. Depois de instalar: comando no MQTT, broker único, backend simulado | Tópico de entrada, serviço motores e backend |
| Serviço `robo-*` reinicia a cada 3 s | CO-01: `TypeError` ao criar o cliente MQTT, na `main` `f9f9874` | `journalctl -u` do serviço e commit instalado |
| Mosquitto não sobe com o exemplo do repositório | CO-05: opção de persistência repetida | `journalctl -u mosquitto` |
| `verificar-telemetria.sh` diz que nada publica | Pode ser alarme falso (CO-14): esperar mais de 30 s pelo tópico `sistema` | `mosquitto_sub` por 1 minuto |
| Atlas não ouve mais | Microfone pode ter ficado fechado depois de um erro (C-01, C-02): reiniciar o `roboteye` | Últimas linhas do log antes do silêncio |
| Para no meio do toque | Repetição do app e timeout dos motores | Intervalos entre comandos e log do vigia |
| GPS sem mapa | Serial/NMEA, fix e mensagem no tópico antes da API | Modelo, porta, amostra real e idade |
| Dados antigos nas telas | `ts`, `idade_s`, bridge e ingestor | Horários de captura/recepção e origem |
| API 401 | Endereço salvo e presença do token correto | HTTP status, sem copiar credencial |
| API 503 em `/saude` | Conexão com o banco | Logs de API/banco |
| Erro de túnel | API de pé e configuração/host do cloudflared | Estado dos serviços e destino do túnel |
| Voz muda após falha USB | Dispositivo, captura/reprodução e recuperação | Log de áudio e identificação USB |
| IA demora ou muda qualidade | Backend/modelo efetivo, rede, contexto e temperatura | Modo rede/local, tempos e carga |
| Painel indica frente, roda parada | Indicação é comando recebido, não sensor | Comparar MQTT, serviço, driver e roda |

Linhas com código (CO, C) vêm da auditoria de 26/12/2026, em software. Lista em [[wiki/planejamento/prioridades]].

## Leituras úteis no Pi

```bash
systemctl status roboteye roboteye-ble mosquitto robo-telemetria
journalctl -u robo-telemetria -n 80 --no-pager
journalctl -u roboteye -n 80 --no-pager
ss -ltnp
```

Unidades ausentes indicam que a instalação precisa ser identificada, não autorizam presumir que o robô usa outro serviço. Não executar comandos de movimento como primeiro teste de conectividade.

Para escutar dados já presentes no broker local:

```bash
mosquitto_sub -h 127.0.0.1 -t 'robo/#' -v
```

Ao registrar logs, remover senhas, tokens e conteúdo de conversas que não precisa constar no projeto. Relacionar cada ocorrência à nota do módulo e ao commit instalado.

## Fontes e conferência

- [orquestrador/README.md](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/README.md)
- [RobotEye/README.md](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/README.md)
- [orquestrador/pi/scripts/verificar-telemetria.sh](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/scripts/verificar-telemetria.sh)

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
