---
title: "Onde queremos ir — melhoria geral da Atlas"
tipo: planejamento
estado_documental: objetivos-confirmados-criterios-propostos
atualizado: 2026-09-09
tags:
  - atlas
  - planejamento
---

# Onde queremos ir — melhoria geral da Atlas

## Direção confirmada pelo usuário em 09/09/2026

Melhorar o projeto como um todo: retirar o ESP32 e manter somente o Raspberry Pi no robô, melhorar a IA e o controle, implementar o GPS e melhorar a comunicação com o banco e a apresentação das informações.

“Somente o Raspberry Pi” foi interpretado como simplificação da eletrônica embarcada e retirada da ponte ESP32. Não foi inferido que a equipe quer proibir a IA opcional em outra máquina ou remover o banco remoto. Essas escolhas adicionais ainda podem ser discutidas.

## Tradução em entregas verificáveis — proposta

| Frente | Resultado desejado | O que já existe | Evidência proposta de conclusão |
|---|---|---|---|
| Um Pi no robô | Operar sem ESP32/serial intermediária | Ponte BLE no Pi | Inicializar sem ESP32, controlar e parar; foto e logs |
| IA melhor | Respostas mais úteis e interação consistente | Ollama, motores de voz, Vosk, reserva e painel | Comparação antes/depois com perguntas fixas e tempos registrados |
| Controle melhor | Movimento previsível e retorno claro | Direcional, repetição, vigia e telas | Ensaios de botão, desconexão, troca de tela e backend real |
| GPS implementado | Posição real disponível e válida | Leitor NMEA e contrato | Amostras físicas até MQTT, banco e mapa, incluindo perda de fix |
| Dados melhores | Informação recente, íntegra e compreensível | Bridge, TimescaleDB, API, app e site | Origem/tempo explícitos, reconexão testada e dados exportáveis |
| Projeto bem documentado | Outra equipe consegue entender e reproduzir | Código, relatórios e este vault | Decisões, instalação, testes e evidências ligados às versões |

## Sequência sugerida

1. **Consolidar base:** inventário físico, versões instaladas, broker único e operação sem ESP32.
2. **Controle e IA:** validar motores/parada e medir conversa, áudio, escuta e estabilidade.
3. **GPS e dados:** ligar sensor, comprovar posição, persistência e visualização reais.
4. **Entrega integrada:** repetir demonstração completa, fechar lacunas e atualizar relatório/estatística.

Controle e IA podem evoluir em frentes paralelas da equipe; integrar frequentemente evita descobrir conflitos de CPU, rede ou configuração no fim. Responsáveis e datas não foram atribuídos sem confirmação.

Autonomia para seguir rotas aparece como possibilidade futura porque o protocolo já existe. O usuário não a definiu como requisito obrigatório deste semestre; não foi incluída como condição para concluir a melhoria geral.

[[wiki/planejamento/plano-do-projeto]] · [[wiki/planejamento/validacao]] · [[wiki/planejamento/equipe-e-entregas]].

## Fontes e conferência

- [[wiki/diario/2026-09-09|Instrução do usuário e registro da sessão]]
- [[wiki/historico/onde-estamos]]


## Projetos parecidos e o que aproveitar

Pesquisa de 26/12/2026. São ideias a testar, não resultados no nosso robô. O código do Max Headbox é GPL: usar como inspiração, sem copiar.

| Fonte | O que faz | Para a Atlas |
|---|---|---|
| [Reachy Mini](https://github.com/pollen-robotics/reachy_mini_conversation_app) | A pessoa interrompe a fala; a expressão acompanha a frase; mostra a demora de cada resposta | Interromper a Atlas falando; humor do rosto por frase; tempo por etapa na página |
| [Max Headbox](https://github.com/syxanash/maxheadbox) | Assistente local no Pi 5 com ferramentas; as perigosas pedem confirmação | Confirmar antes de qualquer ação física pedida por voz |
| [openWakeWord](https://github.com/dscripka/openWakeWord) | Palavra de despertar leve; detector de voz e redução de ruído opcionais. Modelos prontos só em inglês | Feito em 28/12, só com o extrator dele: "Atlas" treinado em português, junto com o Vosk e desligado. Falta comparar no robô e no campus |
| [Eco no PipeWire](https://man.archlinux.org/man/extra/libpipewire/libpipewire-module-echo-cancel.7.en) | Remove a própria voz do microfone; há relatos de resultado irregular | Requisito para interromper a fala; antes, testar viva-voz USB com cancelamento próprio |
| [2 núcleos no Pi 5](https://www.cnx-software.com/2026/12/22/when-2-cores-are-faster-than-4-llm-decoding-on-raspberry-pi-5/) | Modelo pequeno rende mais com 2 núcleos que com 4 | Já fazemos assim, por medida própria |
| [WayWiseR](https://deepwiki.com/das-rise/WayWiseR/3-safety-and-command-arbitration) | Uma última barreira antes do motor zera a velocidade no silêncio e já liga em parada | Temos o vigia de 1 s; avaliar 0,5 s e ligar travado. Botão físico continua necessário |
| [Ingestão sem perda](https://www.tigerdata.com/blog/designing-iiot-ingest-that-survives-cut-uplink) | Chave única com a hora, e repetida é ignorada | Em andamento na segunda rodada |
| [Sistema de arquivos resistente](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-003610-WP-3-Making%20a%20more%20resilient%20file%20system.pdf) | Aviso de bateria acabando, para desligar direito; cartão somente leitura | Desligamento limpo pela bateria; menos escrita no cartão |
| [Robô de recepção do IPB](https://bibliotecadigital.ipb.pt/bitstreams/46b5c652-5aad-4291-8584-3edd8f56e985/download) | Guia de universidade | Responder só com base em fatos conferidos da SETREM |

Ordem sugerida: áudio de volta e medido no robô, interromper a fala, palavra de despertar própria, base de fatos conferida.

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
