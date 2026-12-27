---
title: "Prioridades — a fila de trabalho"
tipo: planejamento
estado_documental: revisado
atualizado: 2026-12-27
tags:
  - atlas
  - planejamento
---

# Prioridades

**Entregas e dependências:** [[wiki/planejamento/plano-do-projeto|Plano do projeto]]. Nesta nota, `AT-*` identifica exclusivamente os achados da revisão técnica de setembro; não confundir com a numeração do [[wiki/historico/backlog|backlog arquivado]].

Atualizado: **2026-12-26** · [[INICIO|Início]] · [[wiki/revisoes/2026-09-09-revisao-tecnica|Evidências e critérios de aceite dos AT]]

> [!warning] Nada desta lista está concluído
> Em 27/12, 105 dos 137 itens têm correção na `main` (orquestrador `b4d984a`, RobotEye `c127662`, app `128da02`). Corpo, nuvem, cara e IA passaram na homologação em software; o app foi aprovado, mas ficou fora do roteiro. **Nada foi instalado no Pi ou na VM, nem testado no robô.** Onde a tabela diz "em branch", a correção já está na `main`.

> [!warning] Controle primeiro
> CO-01, CO-02, CO-03, AT-01 e AT-04 têm correção na `main`, ainda não instalada: instalar e validar na bancada antes de qualquer movimento real. Esta lista não autoriza implantação.

## Contagem em 27/12

| Frente | Corrigidos | Pendentes | Total |
|---|---|---|---|
| Revisão de setembro (AT) | 7 | 9 | 16 |
| Corpo (CO) | 19 | 5 | 24 |
| Aplicativo (APP) | 19 | 6 | 25 |
| Voz, rosto, página e BLE (C) | 19 | 8 | 27 |
| IA (IA) | 20 | 2 | 22 |
| Nuvem e site (NUV) | 21 | 2 | 23 |
| **Total** | **105** | **32** | **137** |

"Corrigido" é correção completa na `main`, não item concluído. Item **parcial** conta como pendente.

## Os primeiros da fila

1. **Instalar com o dono por perto:** Pi e VM. A ponte e os motores vão juntos (AT-04).
2. **Validar no robô:** ligar e parar, primeiro na bancada, com as rodas no ar. Protocolo em [[wiki/planejamento/validacao]].
3. **P1 ainda pendentes:** AT-05, AT-06, AT-08 e AT-09. Não há P0 sem correção na `main`.
4. **Testes automáticos:** AT-15.
5. **Depois:** os demais P2 e P3 pendentes.

## Achados da revisão de setembro (AT)

| ID | Prioridade | Trabalho | Status | Evidência |
|---|---|---|---|---|
| AT-01 | P0 | Corrida de movimento depois de STOP | em andamento | Corrigido em branch `equipe/app` `c4598f3`, `2679300`; aprovado, fora do roteiro de homologação |
| AT-02 | P1 | Conninfo inválido na API | em validacao | `836593f` na `main` desde 10/09; conexão real mostrou limite de 8 s. Escape da senha homologado em software, `equipe/nuvem` `d864ff3` |
| AT-03 | P1 | Consultas bloqueantes | em andamento | Homologado em software, `equipe/nuvem` `0a8d7db` |
| AT-04 | P1 | Comandos antigos na fila MQTT | em andamento | Homologado em software com ponte e motores juntos: `equipe/cara` `60270ee`, `fe0f4eb` e `equipe/corpo` `c201f6a`. Os dois lados têm de ir juntos ao robô |
| AT-05 | P1 | Perdas e duplicações de telemetria | em andamento | **Parcial.** Queda e volta homologadas em software (5000 de 5000 mensagens): `equipe/nuvem` `42e3844`, `97de9bc` e `equipe/corpo` `9624724`. Linha repetida na reentrega: corrigida em `24b0fa3`. **Falta:** ensaiar com o Pi e a VM, e tratar as repetidas já gravadas |
| AT-06 | P1 | Identidade e isolamento por robô | pendente | 26/12: segue valendo |
| AT-07 | P1 | Credenciais Wi-Fi nos logs | em andamento | Homologado em software, nos dois lados: `equipe/cara` `80a6c6a`, `6736ac9` e `equipe/corpo` `f95fbf3` |
| AT-08 | P1 | Autorização do controle BLE | bloqueado | Depende de decisão do dono sobre pareamento |
| AT-09 | P1 | Transporte e permissões cloud | pendente | 26/12: segue valendo |
| AT-10 | P1 | Rollback de dependências | em andamento | Homologado em software, `equipe/cara` `c9091a7`. A atualização no Pi não foi ensaiada |
| AT-11 | P2 | Custo de consultas e retenção | pendente | Retenção é decisão do dono |
| AT-12 | P2 | Contrato de tempo, payload e cursor | em andamento | **Parcial.** Homologado em software: `equipe/nuvem` `d00b244` e `equipe/corpo` `51b1cae`. Falta o cursor |
| AT-13 | P2 | Limites do servidor de configuração | em andamento | Homologado em software, `equipe/cara` `44b500f`, `a50ae6e` |
| AT-14 | P2 | Instalação integrada de broker | em andamento | **Parcial.** Receita do broker e instalador homologados do zero, em x86 (CO-04, CO-05). Falta a instalação integrada |
| AT-15 | P2 | CI e testes das fronteiras | em andamento | **Parcial.** Roteiro único em `equipe/homologacao` até `8a62015`. Workflow de testes do app pronto e aprovado (`d355ff6`), fora da `main`: o envio exige a permissão `workflow` no login do GitHub. O app ainda publica sem testar |
| AT-16 | P2 | Operação, backups e recursos | pendente | 26/12: segue sem backup do banco no repositório. O teto de log dos contêineres está em NUV-09 |

## Achados novos da auditoria de 26/12

São 121, com o ID do relatório de cada frente. Base: app `0b418e3`, orquestrador `f9f9874`, RobotEye `78c8b96`.

Evidência: **R** reproduzido em software · **E** análise estática (leitura do código) · **H** hipótese que só o robô ou o servidor confirma. 🔒 o detalhe fica no relatório interno, porque este vault é público.

"Homologado em software" quer dizer que a branch passou nas duas rodadas da homologação de 26/12, com suítes e provas integradas. Não quer dizer que cada item teve prova própria. "Corrigido em branch" ficou fora do roteiro. Commits de `equipe/cara` e `equipe/ia` foram homologados juntos.

### Corpo (CO)

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| CO-01 | P0 | Nenhum serviço do corpo liga com a `main` atual | R | em andamento: homologado em software, `equipe/corpo` `67fd14e` |
| CO-02 | P1 | Valor numérico inválido em comando de motor | R | em andamento: homologado em software, `equipe/corpo` `0545410` |
| CO-03 | P1 | Falha de GPIO ao parar não é tentada de novo | R | em andamento: homologado em software, `equipe/corpo` `be0b14a` |
| CO-04 | P1 | `install.sh` não funciona no Pi e atrapalha o que já roda | R/E | em andamento: homologado em software, `equipe/corpo` `1a08ce4`. Instalação do zero em x86; no Pi, não |
| CO-05 | P1 | Receita do broker do apt impede o Mosquitto de subir | R | em andamento: homologado em software, `equipe/corpo` `9624724` |
| CO-06 | P2 | `motores` pode cair para simulação sem avisar no status | E | em andamento: homologado em software, `equipe/corpo` `51b1cae`, `bb3df7f` |
| CO-07 | P2 | Queda de energia apaga a telemetria guardada | R | em andamento: homologado em software, `equipe/corpo` `9624724` |
| CO-08 | P2 | Status "frente" fica gravado com o robô parado | R | em andamento: homologado em software, `equipe/corpo` `51b1cae` |
| CO-09 | P2 | Nada vigia o laço dos motores | E | em andamento: homologado em software, `equipe/corpo` `bb3df7f`, `8be6d90`. O vigia do systemd só o robô comprova |
| CO-10 | P2 | `VELOCIDADE_PADRAO` da unidade não tem efeito | R | em andamento: homologado em software, `equipe/corpo` `ad1e670` |
| CO-11 | P2 | Sentença corrompida derruba o serviço de GPS | R | em andamento: homologado em software, `equipe/corpo` `e13d76a` |
| CO-12 | P2 | Conectar o Wi-Fi bloqueia o MQTT do serviço | R | em andamento: homologado em software, `equipe/corpo` `50da035`. Sem `nmcli` real |
| CO-13 | P2 | Sem rede, o corpo demora a subir | E/H | em andamento: homologado em software, `equipe/corpo` `bb3df7f`. Tempo de boot só no robô |
| CO-14 | P2 | `verificar-telemetria.sh` dá alarme falso | E | em andamento: corrigido em branch, `equipe/corpo` `e56c2d6`. Sem teste, só leitura |
| CO-15 | P3 | Comando com formato estranho some com exceção no log | R | em andamento: homologado em software, `equipe/corpo` `0545410`, `7196029` |
| CO-16 | P3 | Comando retido seria repetido a cada reconexão | E | em andamento: homologado em software, `equipe/corpo` `4171a8b` |
| CO-17 | P3 | Serviço rodado à mão briga com o do systemd | R | em andamento: corrigido em branch, `equipe/corpo` `78bc68d`. A documentação manda parar o serviço antes |
| CO-18 | P3 | Broker ausente no início derruba o processo | R | em andamento: homologado em software, `equipe/corpo` `4171a8b` |
| CO-19 | P3 | GPS sem sinal deixa a última posição como válida | E | pendente |
| CO-20 | P3 | Drivers podem energizar entre o boot e o serviço | H | pendente |
| CO-21 | P3 | Pulso dos motores disputa CPU com a IA | H | pendente |
| CO-22 | P3 | `testar.sh` não roda os testes de `telemetria` | E | em andamento: homologado em software, `equipe/homologacao` `73db002`. É o roteiro usado nas duas rodadas |
| CO-23 | P3 | Script de senha do broker apaga os outros usuários | E | pendente. O nome do script na ajuda foi corrigido (`equipe/nuvem` `4743f4c`); apagar os outros usuários continua |
| CO-24 | P3 | Sem relógio no Pi, telemetria entra na hora errada | H | pendente. Visto no Pi em 26/12: sobe com a data do último desligamento |

### Aplicativo (APP)

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| APP-01 | P1 | Repetição de movimento sobrevive à queda e à reconexão | E | em andamento: corrigido em branch, `equipe/app` `c4598f3`, `2679300` |
| APP-02 | P1 | STOP espera na fila atrás de movimentos | E | em andamento: corrigido em branch, `equipe/app` `cea0221`, `f9c0106` |
| APP-03 | P1 | Falha de escrita deixa conexão fantasma | E | em andamento: corrigido em branch, `equipe/app` `ae165fc` |
| APP-04 | P1 | "Agora" congela como se estivesse ao vivo | E | em andamento: corrigido em branch, `equipe/app` `cf6a270` |
| APP-05 | P1 | Cabeçalho diz "em silêncio" com o robô publicando | E | em andamento: corrigido em branch, `equipe/app` `254016c` |
| APP-06 | P2 | Salvar filtro quebra com Conversa ou IA | E | em andamento: corrigido em branch, `equipe/app` `17ae249` |
| APP-07 | P2 | Paginação de eventos com nome trocado (é NUV-01, na API) | E | em andamento: homologado em software, `equipe/nuvem` `a58f230` |
| APP-08 | P2 | Permissão negada vira "nenhum robô" | E | em andamento: corrigido em branch, `equipe/app` `b3410e0`. O aviso só existe no Android |
| APP-09 | P2 | Busca BLE depende de localização (exige release) | E | pendente |
| APP-10 | P2 | Voltar do Android não desconecta | E | em andamento: corrigido em branch, `equipe/app` `2679300`, `c4a41d2` |
| APP-11 | P2 | Dedo escorrega 18 px e o robô para | E | em andamento: corrigido em branch, `equipe/app` `d60cf40` |
| APP-12 | P2 | Limite de pedidos por IP afeta vários celulares (ver NUV-03) | E | em andamento, **parcial**: `equipe/nuvem` `9166024`. O app ganhou cota própria, mas ela ainda é por IP |
| APP-13 | P2 | Conectar muda a IA do robô (decisão do dono) | E | pendente: decisão do dono |
| APP-14 | P2 | Distância do percurso subestimada | E | em andamento: corrigido em branch, `equipe/app` `c378bf2` |
| APP-15 | P2 | Horário sem data em 7 e 30 dias | E | em andamento: corrigido em branch, `equipe/app` `0b51cbe`, `b3208ab`, `de35b6b` |
| APP-16 | P2 | Rota "enviada" sem confirmação do robô | E | em andamento, **parcial**: `equipe/app` `312c90f`. O texto avisa que o robô ainda não segue a rota; falta a confirmação |
| APP-17 | P3 | STOP vai uma vez só, sem confirmação | E | em andamento: corrigido em branch, `equipe/app` `9000a3f`. O STOP é repetido; confirmação do robô não existe |
| APP-18 | P3 | Falha ao checar atualização aparece como "atualizada" | E | em andamento: corrigido em branch, `equipe/app` `e5dcac2` |
| APP-19 | P3 | Ajustes gravam antes de testar | E | em andamento: na `main`, `036ccab` |
| APP-20 | P3 | Idade ausente vira "agora" | E | em andamento: corrigido em branch, `equipe/app` `295b17e` |
| APP-21 | P3 | Filtro com as 5 fontes antigas volta para "todas" | E | em andamento: na `main`, `eec9ea2` |
| APP-22 | P3 | Toque no gráfico pode passar do fim da série | E | em andamento: corrigido em branch, `equipe/app` `475ee05` |
| APP-23 | P3 | Queda não mostra o erro nem oferece reconectar | E | em andamento: na `main`, `e290600` |
| APP-24 | P3 | Regras da esteira de publicação | E | em andamento, **parcial**: ver AT-15 |
| APP-25 | P3 | iOS ainda com identificador de exemplo | E | pendente |

### Voz, rosto, página e BLE (C)

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| C-01 | P1 | Surdez permanente quando o modelo falha no meio da resposta | R | em andamento: homologado em software, `equipe/cara` `02b8b7f` |
| C-02 | P1 | `/parar` deixa o microfone fechado | R | em andamento: homologado em software, `equipe/ia` `4d3c7c1` e `equipe/cara` `0e3fb81` |
| C-03 | P1 | Erro inesperado na síntese mata a voz | R | em andamento: homologado em software, `equipe/cara` `6b40f7d` |
| C-04 | P1 | Dois celulares no BLE perdem comando, inclusive parada | R | em andamento: homologado em software, `equipe/cara` `69bfa2d` |
| C-05 | P1 | Atualização cortada no meio fica pela metade | R | em andamento: homologado em software, `equipe/cara` `c9091a7` |
| C-06 | P1 | Versão ruim é reaplicada em todo boot | R | em andamento: homologado em software, `equipe/cara` `c9091a7` |
| C-07 | P1 | Botões Atualizar e Reiniciar não funcionam no robô instalado | R/E | em andamento: homologado em software, `equipe/cara` `3fab56c`. No robô já instalado, exige rodar o setup com `--service` |
| C-08 | P1 | Validação do que a página salva na configuração 🔒 | R | em andamento: homologado em software, `equipe/cara` `836776f` |
| C-09 | P2 | Bloqueio por tentativas na página do robô 🔒 | R | em andamento: homologado em software, `equipe/cara` `988e908`, `0419ff8` |
| C-10 | P2 | A atualização reinicia no meio da resposta | R | pendente |
| C-11 | P2 | Whisper e Kokoro não carregam | R | em andamento: homologado em software, `equipe/cara` `c776da9`. Testado com pacotes falsos |
| C-12 | P2 | Salvar troca voz e persona sem ninguém pedir | E | em andamento: homologado em software, `equipe/cara` `20c37e5`, `976e107` |
| C-13 | P2 | Exibição de dados externos na página do robô 🔒 | E | em andamento: homologado em software, `equipe/cara` `f2b15d5` |
| C-14 | P2 | Sem microfone no arranque, surda até reiniciar | E | pendente. Visto no Pi em 26/12: sem placa de som no arranque, a escuta não voltou |
| C-15 | P2 | Laço de "Não entendi. Pode repetir?" | E/R | em andamento, **parcial**: `equipe/cara` `938e1ed`. "Desculpa", "piada" e "kkkk" passam; outras palavras soltas ainda repetem o pedido |
| C-16 | P2 | A atualização não reinicia a ponte BLE | E | em andamento: homologado em software, `equipe/cara` `c9091a7` |
| C-17 | P2 | A verificação de saúde não vê a face | E | em andamento: homologado em software, `equipe/cara` `c9091a7` |
| C-18 | P2 | Ouvindo, ela olha para o lado | R | em andamento: homologado em software, `equipe/cara` `6048e33` |
| C-19 | P2 | Saltos de um quadro na animação | R | em andamento: homologado em software, `equipe/cara` `b61ab5e`, `d583457`, `61de3dd`, `65fb72c` |
| C-20 | P3 | Piscadas de acordar chegam atrasadas | R | em andamento: homologado em software, `equipe/cara` `6749a4c` |
| C-21 | P3 | Gatilho corta palavras da pergunta | R | em andamento: homologado em software, `equipe/cara` `c259d6b` |
| C-22 | P3 | Espera para reabrir o microfone nunca volta a 1 s | E | pendente |
| C-23 | P3 | Validar a configuração mexe no processo inteiro | E | pendente |
| C-24 | P3 | Cada aba da página gasta CPU do Pi | E | em andamento: homologado em software, `equipe/cara` `ea14d7d` |
| C-25 | P3 | Privacidade do log de escuta (decisão do dono) | E | pendente: decisão do dono |
| C-26 | P3 | `configurar-audio.sh` não reconhece a própria placa | E | pendente |
| C-27 | P3 | Contraste baixo e selo verde na página | R | em andamento, **parcial**: `equipe/cara` `af13d61`. Contraste corrigido; o selo segue verde |

### IA (IA)

> [!warning] As notas do modelo valem menos do que parecem
> 64/72 e 48/56 são reais, mas o corretor aceita algumas respostas erradas (IA-05), houve uma rodada só (IA-06) e parte das perguntas está no treino (IA-07). O platô é plausível, não provado. Depois de corrigir o corretor, as notas novas não se comparam com as antigas.

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| IA-01 | P1 | Conta com o resultado junto sai errada | R | em andamento: homologado em software, `equipe/ia` `4dad5b7` |
| IA-02 | P1 | Resposta velha continua depois de nova pergunta (página e terminal) | R | em andamento: homologado em software, `equipe/ia` `4d3c7c1`, `d938d54` |
| IA-03 | P1 | "três" e "milhões" saem sem acento na voz local | R | em andamento: homologado em software, `equipe/ia` `0988c21`. Som não ouvido |
| IA-04 | P1 | Quem conta que foi ofendido leva bronca | R | em andamento: homologado em software, `equipe/ia` `4cf8a38`, `b5221e5`, `f175765` |
| IA-05 | P1 | O corretor da prova e da bateria aceita resposta errada | R | em andamento: homologado em software, `equipe/ia` `5c95ec4`, `5b2d454`, `c554b4d`, `b265e91` |
| IA-06 | P2 | As notas não distinguem os modelos (uma rodada só) | E | em andamento: homologado em software, `equipe/ia` `5c95ec4`. Três rodadas por padrão; falta medir a nova base no Pi |
| IA-07 | P2 | Parte da prova e da bateria aparece no treino | R | em andamento, **parcial**: `equipe/ia` `fd98c7e`. A prova saiu do treino; a bateria, não. O modelo atual não foi treinado de novo |
| IA-08 | P2 | O corte de laço mutila resposta certa | R | em andamento: homologado em software, `equipe/ia` `2724cbb`, `3349df4` |
| IA-09 | P2 | Falha ao aquecer mata a conversa até reiniciar | R | em andamento: homologado em software, `equipe/ia` `7fb7cc3` |
| IA-10 | P2 | Erro do modelo suja a conversa e deixa silêncio | R | em andamento: homologado em software, `equipe/ia` `7fb7cc3`, `d938d54` |
| IA-11 | P2 | Histórico cheio começa por resposta sem pergunta | R | em andamento: homologado em software, `equipe/ia` `7694273` |
| IA-12 | P2 | Leituras erradas de números na voz | R | em andamento: homologado em software, `equipe/ia` `6fb024f` |
| IA-13 | P2 | Piada dispara sem ninguém pedir | R | em andamento: homologado em software, `equipe/ia` `74db761` |
| IA-14 | P2 | IA de rede sem o modelo fica alternando (sem uso hoje) | R | em andamento: homologado em software, `equipe/ia` `c988c47` |
| IA-15 | P2 | Respostas prontas que a voz nunca alcança | R | em andamento: homologado em software, `equipe/cara` `c259d6b`, `938e1ed` |
| IA-16 | P3 | `LLM_HISTORY=0` é aceito e a pergunta não chega ao modelo | R | em andamento: homologado em software, `equipe/ia` `6e6ad25` |
| IA-17 | P3 | Respostas prontas marcam gênero | E | em andamento: homologado em software, `equipe/ia` `48b8949`, `17b455b` |
| IA-18 | P3 | Contagem de xingamentos não zera com a conversa | E | em andamento: homologado em software, `equipe/ia` `4d4be52` |
| IA-19 | P3 | Linguagem neutra troca frase sobre outra pessoa | R | em andamento: homologado em software, `equipe/ia` `48b8949` |
| IA-20 | P3 | Contas com número muito pequeno ou muito grande | R | em andamento: homologado em software, `equipe/ia` `44b6571` |
| IA-21 | P3 | Telemetria pode trazer o nome do modelo errado | E | em andamento: homologado em software, `equipe/ia` `fec81d7` |
| IA-22 | P3 | Caminhos antigos no script de treino | E | pendente |

### Nuvem e site (NUV)

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| NUV-01 | P2 | Paginação de eventos nunca avança | R | em andamento: homologado em software, `equipe/nuvem` `a58f230` |
| NUV-02 | P2 | Evento com relógio adiantado congela o painel | R | em andamento: homologado em software, `equipe/nuvem` `d84a8b8` |
| NUV-03 | P2 | Visitantes da mesma rede bloqueiam o app | R | em andamento: homologado em software, `equipe/nuvem` `9166024` |
| NUV-04 | P2 | Demonstração aparece como dado real | R | em andamento: homologado em software, `equipe/nuvem` `e40e39e`, `45cc870` |
| NUV-05 | P2 | `--limpar` não basta, a demonstração volta | R | em andamento: homologado em software, `equipe/nuvem` `258b780` |
| NUV-06 | P2 | Mensagem malformada derruba o ingestor | R/E | em andamento: homologado em software, `equipe/nuvem` `83988e9` |
| NUV-07 | P2 | `ambiente-local.sh` sempre termina em falha | E | em andamento: corrigido em branch, `equipe/nuvem` `19ba4eb`. Fora do roteiro |
| NUV-08 | P2 | Resumo que falha é refeito a cada visita | R/H | em andamento: homologado em software, `equipe/nuvem` `6a3144b` |
| NUV-09 | P2 | Logs dos contêineres sem teto | E | em andamento: homologado em software, `equipe/nuvem` `11646e7` |
| NUV-10 | P2 | Privacidade das rotas públicas (parte é decisão do dono) 🔒 | R | pendente |
| NUV-11 | P3 | Leitura ausente aparece como zero | R | em andamento: homologado em software, `equipe/nuvem` `d8edeb2` |
| NUV-12 | P3 | Interface de rede vazia interrompe o painel | R | em andamento: homologado em software, `equipe/nuvem` `d8edeb2` |
| NUV-13 | P3 | Primeiro pedido falha depois de o banco reiniciar | R | em andamento: homologado em software, `equipe/nuvem` `013a721` |
| NUV-14 | P3 | Banco fora e entrada ruim viram erro 500 | R | em andamento: homologado em software, `equipe/nuvem` `d00b244` |
| NUV-15 | P3 | `publicar-site.sh` não reconhece a montagem atual | E | em andamento: corrigido em branch, `equipe/nuvem` `ed01ce4`. Fora do roteiro |
| NUV-16 | P3 | Credenciais do túnel além do necessário 🔒 | E | em andamento: corrigido em branch, `equipe/nuvem` `4743f4c`, `f0c588f`. Só documentação e comentário |
| NUV-17 | P3 | Banco sobe sem o ajuste de memória da imagem | E | em andamento: homologado em software, `b81e633`. Vale para banco novo |
| NUV-18 | P3 | Instrução de schema pode apagar o histórico | E | em andamento, **parcial**: `equipe/nuvem` `7460854`. O comentário foi corrigido; falta a trava no script local |
| NUV-19 | P3 | Variáveis do `.env` que não chegam à API | E | em andamento: homologado em software, `equipe/nuvem` `4164375` |
| NUV-20 | P3 | Custo do limitador de pedidos 🔒 | R | em andamento: homologado em software, `equipe/nuvem` `f48d6c2`, `9c28bba` |
| NUV-21 | P3 | Cabeçalhos de proteção do site 🔒 | E | em andamento: na `main`, `943c978` |
| NUV-22 | P3 | Documentação automática da API aberta | R | em andamento: na `main`, `03bc1b9` |
| NUV-23 | P3 | Dependabot não cobre o ingestor nem os Dockerfiles | R | em andamento: na `main`, `0312949` |

## Decisões que dependem do dono

- AT-08: exigir pareamento ou PIN no BLE.
- AT-11: por quanto tempo guardar o histórico.
- APP-13: se conectar o celular pode trocar a IA do robô.
- IA: responder a hora certa e o que dizer quando o modelo falha.
- C-25: o que da escuta vai para o log.
- NUV-04 e NUV-10: mostrar demonstração no site público e com que precisão mostrar a posição.

## Status

`pendente` → `em andamento` → `em validacao` → `concluido`.

`em andamento` inclui o que está corrigido em branch, mesmo aprovado e homologado em software. `em validacao` é o que já está na `main` e aguarda aceite. `bloqueado`: explicar a dependência concreta.

Ao concluir, ligar commit ou PR, testes e resultado de aceite. Separar sempre: corrigido em branch, homologado em software, publicado e validado no robô. Compilar não basta para fechar um achado.

Fontes: relatórios internos de 26/12 (app, corpo, nuvem, voz/rosto, IA, validação de código e homologação), leitura do código e `git log` das branches `equipe/*`.
