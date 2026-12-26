---
title: "Wi-Fi — provisionamento e estado"
tipo: modulo
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - modulo
---

# Wi-Fi — provisionamento e estado

O serviço `pi/services/wifi` assina `robo/wifi/comando` e usa NetworkManager por `nmcli`. O roteador admite `conectar`, `listar` e `status`; a validação/aplicação está no módulo `rede.py`.

O comando de configuração entra pelo mesmo caminho das direções. Credenciais reais ficam fora do vault. O estado é publicado em `robo/sistema/wifi`, contendo conectado, SSID, IP e timestamp, e pode ser espelhado para a nuvem.

Conferido no código em 26/12/2026: o serviço não está instalado no Pi e não liga com a `main` atual (CO-01). Enquanto conecta, ele para de atender o MQTT (CO-12). Instalar depende da decisão sobre autorização no BLE (AT-08).

## Pontos de operação

- `robo-wifi.service` depende do ambiente e das permissões para alterar rede.
- A perda da rede não deve tirar o controle BLE do caminho local.
- O RobotEye inclui diagnóstico de rádio e scripts para separar o uso de Wi-Fi/Bluetooth; a existência do script não comprova qual adaptador está em uso hoje.
- Estado publicado no MQTT não garante confirmação de aplicação na interface do app. É uma melhoria a planejar.

O teste deve cobrir rede válida/inválida, retorno de status, reconexão da bridge e continuidade do BLE. [[wiki/configuracao/diagnostico]] e [[wiki/planejamento/prioridades]].

## Fontes e conferência

- [orquestrador/pi/services/wifi/src/wifi/rede.py](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/services/wifi/src/wifi/rede.py)
- [orquestrador/pi/services/wifi/src/wifi/main.py](https://github.com/setrem-robot/orquestrador/blob/f9f9874666c60cb3bced93d3e2d66c72481a965c/pi/services/wifi/src/wifi/main.py)
- [RobotEye/src/roboteye/radio.py](https://github.com/setrem-robot/atlas_ai_v2/blob/78c8b96826cedeac27f652d8decb487fb82fcb11/src/roboteye/radio.py)

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
