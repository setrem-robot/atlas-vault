---
title: "Prioridades — a fila de trabalho"
tipo: planejamento
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - planejamento
---

# Prioridades

**Entregas e dependências:** [[wiki/planejamento/plano-do-projeto|Plano do projeto]]. Nesta nota, `AT-*` identifica exclusivamente os achados da revisão técnica de setembro; não confundir com a numeração do [[wiki/historico/backlog|backlog arquivado]].

Atualizado: **2026-12-26** · [[INICIO|Início]] · [[wiki/revisoes/2026-09-09-revisao-tecnica|Evidências e critérios de aceite dos AT]]

> [!warning] Nada desta lista está pronto
> Em 26/12, às 16:55, havia correções em branches locais `equipe/*`. **Nenhuma foi aprovada, homologada, publicada nem testada no robô.** "Em andamento" aqui não quer dizer resolvido.

> [!warning] Controle primeiro
> Resolver CO-01, CO-02, CO-03, AT-01 e AT-04 antes de qualquer movimento real. Esta lista não autoriza implantação.

## Os primeiros da fila

1. **O corpo ligar e parar direito:** CO-01, CO-02, CO-03, AT-01, AT-04, APP-01, APP-02, APP-03, C-04.
2. **Instalar sem estragar o que roda:** CO-04, CO-05, AT-14.
3. **A Atlas não ficar surda nem muda, e não errar conta:** C-01, C-02, C-03, IA-01 a IA-04.
4. **Atualização confiável do robô:** C-05, C-06, C-07, AT-10.
5. **Dados honestos na tela:** APP-04, APP-05, NUV-01, NUV-02, NUV-04.
6. **Testes e medidas confiáveis:** AT-15, IA-05.
7. **Segurança e acesso:** AT-07, AT-08, AT-09, AT-13, C-08.
8. **Depois:** AT-05, AT-06, AT-11, AT-12, AT-16.

## Achados da revisão de setembro (AT)

| ID | Prioridade | Trabalho | Status | Evidência |
|---|---|---|---|---|
| AT-01 | P0 | Corrida de movimento depois de STOP | pendente | 26/12: segue no app `0b418e3` (leitura do código) |
| AT-02 | P1 | Conninfo inválido na API | em validacao | `836593f` na `main` desde 10/09. 26/12: conexão real mostra limite de 8 s. Escape da senha corrigido em branch `equipe/nuvem` `d864ff3` |
| AT-03 | P1 | Consultas bloqueantes | em andamento | 26/12: reproduzido; corrigido em branch `equipe/nuvem` `0a8d7db` |
| AT-04 | P1 | Comandos antigos na fila MQTT | em andamento | 26/12: reproduzido com broker real. Lado da ponte corrigido em branch `equipe/cara` `60270ee`, `fe0f4eb`; motores corrigido em branch `equipe/corpo` `c201f6a` |
| AT-05 | P1 | Perdas e duplicações de telemetria | em andamento | 11/09: fila e reenvio configurados no Pi, caminho feliz validado. 02/10: nuvem na VM do LARCC, alcançada por VPN. **Falta:** ensaiar queda e reenvio; ver CO-07 e NUV-05 |
| AT-06 | P1 | Identidade e isolamento por robô | pendente | 26/12: segue valendo |
| AT-07 | P1 | Credenciais Wi-Fi nos logs | em andamento | Ponte corrigido em branch `equipe/cara` `80a6c6a`; roteador corrigido em branch `equipe/corpo` `f95fbf3` |
| AT-08 | P1 | Autorização do controle BLE | bloqueado | Depende de decisão do dono sobre pareamento |
| AT-09 | P1 | Transporte e permissões cloud | pendente | 26/12: segue valendo |
| AT-10 | P1 | Rollback de dependências | em andamento | 26/12: reproduzido; corrigido em branch `equipe/cara` `c9091a7` |
| AT-11 | P2 | Custo de consultas e retenção | pendente | Retenção é decisão do dono |
| AT-12 | P2 | Contrato de tempo, payload e cursor | em andamento | Parte da API corrigido em branch `equipe/nuvem` `d00b244`; horário no status dos motores corrigido em branch `equipe/corpo` `51b1cae`; falta o cursor |
| AT-13 | P2 | Limites do servidor de configuração | em andamento | 26/12: reproduzido; corrigido em branch `equipe/cara` `44b500f` |
| AT-14 | P2 | Instalação integrada de broker | pendente | 26/12: a receita atual impede o broker de subir (CO-05, corrigido em branch); falta a instalação integrada |
| AT-15 | P2 | CI e testes das fronteiras | pendente | 26/12: app publica sem testar; orquestrador sem CI. Foi como CO-01 e C-11 passaram |
| AT-16 | P2 | Operação, backups e recursos | pendente | 26/12: segue sem backup do banco no repositório |

## Achados novos da auditoria de 26/12

São 121, com o ID do relatório de cada frente. Base: app `0b418e3`, orquestrador `f9f9874`, RobotEye `78c8b96`.

Evidência: **R** reproduzido em software · **E** análise estática (leitura do código) · **H** hipótese que só o robô ou o servidor confirma. 🔒 o detalhe fica no relatório interno, porque este vault é público.

### Corpo (CO)

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| CO-01 | P0 | Nenhum serviço do corpo liga com a `main` atual | R | em andamento: corrigido em branch `equipe/corpo` `67fd14e` |
| CO-02 | P1 | Valor numérico inválido em comando de motor | R | em andamento: corrigido em branch `equipe/corpo` `0545410` |
| CO-03 | P1 | Falha de GPIO ao parar não é tentada de novo | R | em andamento: corrigido em branch `equipe/corpo` `be0b14a` |
| CO-04 | P1 | `install.sh` não funciona no Pi e atrapalha o que já roda | R/E | pendente |
| CO-05 | P1 | Receita do broker do apt impede o Mosquitto de subir | R | em andamento: corrigido em branch `equipe/corpo` `9624724` |
| CO-06 | P2 | `motores` pode cair para simulação sem avisar no status | E | em andamento: corrigido em branch `equipe/corpo` `51b1cae` |
| CO-07 | P2 | Queda de energia apaga a telemetria guardada | R | em andamento: corrigido em branch `equipe/corpo` `9624724` |
| CO-08 | P2 | Status "frente" fica gravado com o robô parado | R | em andamento: corrigido em branch `equipe/corpo` `51b1cae` |
| CO-09 | P2 | Nada vigia o laço dos motores | E | pendente |
| CO-10 | P2 | `VELOCIDADE_PADRAO` da unidade não tem efeito | R | pendente |
| CO-11 | P2 | Sentença corrompida derruba o serviço de GPS | R | pendente |
| CO-12 | P2 | Conectar o Wi-Fi bloqueia o MQTT do serviço | R | pendente |
| CO-13 | P2 | Sem rede, o corpo demora a subir | E/H | pendente |
| CO-14 | P2 | `verificar-telemetria.sh` dá alarme falso | E | em andamento: corrigido em branch `equipe/corpo` `e56c2d6` |
| CO-15 | P3 | Comando com formato estranho some com exceção no log | R | em andamento: corrigido em branch `equipe/corpo` `0545410` |
| CO-16 | P3 | Comando retido seria repetido a cada reconexão | E | em andamento: corrigido em branch `equipe/corpo` `4171a8b` |
| CO-17 | P3 | Serviço rodado à mão briga com o do systemd | R | pendente |
| CO-18 | P3 | Broker ausente no início derruba o processo | R | em andamento: corrigido em branch `equipe/corpo` `4171a8b` |
| CO-19 | P3 | GPS sem sinal deixa a última posição como válida | E | pendente |
| CO-20 | P3 | Drivers podem energizar entre o boot e o serviço | H | pendente |
| CO-21 | P3 | Pulso dos motores disputa CPU com a IA | H | pendente |
| CO-22 | P3 | `testar.sh` não roda os testes de `telemetria` | E | pendente |
| CO-23 | P3 | Script de senha do broker apaga os outros usuários | E | pendente |
| CO-24 | P3 | Sem relógio no Pi, telemetria entra na hora errada | H | pendente |

### Aplicativo (APP)

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| APP-01 | P1 | Repetição de movimento sobrevive à queda e à reconexão | E | pendente |
| APP-02 | P1 | STOP espera na fila atrás de movimentos | E | pendente |
| APP-03 | P1 | Falha de escrita deixa conexão fantasma | E | pendente |
| APP-04 | P1 | "Agora" congela como se estivesse ao vivo | E | pendente |
| APP-05 | P1 | Cabeçalho diz "em silêncio" com o robô publicando | E | pendente |
| APP-06 | P2 | Salvar filtro quebra com Conversa ou IA | E | pendente |
| APP-07 | P2 | Paginação de eventos com nome trocado (é NUV-01, na API) | E | pendente |
| APP-08 | P2 | Permissão negada vira "nenhum robô" | E | pendente |
| APP-09 | P2 | Busca BLE depende de localização (exige release) | E | pendente |
| APP-10 | P2 | Voltar do Android não desconecta | E | pendente |
| APP-11 | P2 | Dedo escorrega 18 px e o robô para | E | pendente |
| APP-12 | P2 | Limite de pedidos por IP afeta vários celulares (ver NUV-03) | E | pendente |
| APP-13 | P2 | Conectar muda a IA do robô (decisão do dono) | E | pendente |
| APP-14 | P2 | Distância do percurso subestimada | E | pendente |
| APP-15 | P2 | Horário sem data em 7 e 30 dias | E | pendente |
| APP-16 | P2 | Rota "enviada" sem confirmação do robô | E | pendente |
| APP-17 | P3 | STOP vai uma vez só, sem confirmação | E | pendente |
| APP-18 | P3 | Falha ao checar atualização aparece como "atualizada" | E | pendente |
| APP-19 | P3 | Ajustes gravam antes de testar | E | pendente |
| APP-20 | P3 | Idade ausente vira "agora" | E | pendente |
| APP-21 | P3 | Filtro com as 5 fontes antigas volta para "todas" | E | pendente |
| APP-22 | P3 | Toque no gráfico pode passar do fim da série | E | pendente |
| APP-23 | P3 | Queda não mostra o erro nem oferece reconectar | E | pendente |
| APP-24 | P3 | Regras da esteira de publicação | E | pendente |
| APP-25 | P3 | iOS ainda com identificador de exemplo | E | pendente |

### Voz, rosto, página e BLE (C)

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| C-01 | P1 | Surdez permanente quando o modelo falha no meio da resposta | R | em andamento: corrigido em branch `equipe/cara` `02b8b7f` |
| C-02 | P1 | `/parar` deixa o microfone fechado | R | pendente |
| C-03 | P1 | Erro inesperado na síntese mata a voz | R | em andamento: corrigido em branch `equipe/cara` `6b40f7d` |
| C-04 | P1 | Dois celulares no BLE perdem comando, inclusive parada | R | em andamento: corrigido em branch `equipe/cara` `69bfa2d` |
| C-05 | P1 | Atualização cortada no meio fica pela metade | R | em andamento: corrigido em branch `equipe/cara` `c9091a7` |
| C-06 | P1 | Versão ruim é reaplicada em todo boot | R | em andamento: corrigido em branch `equipe/cara` `c9091a7` |
| C-07 | P1 | Botões Atualizar e Reiniciar não funcionam no robô instalado | R/E | em andamento: corrigido em branch `equipe/cara` `3fab56c` |
| C-08 | P1 | Validação do que a página salva na configuração 🔒 | R | em andamento: corrigido em branch `equipe/cara` `836776f` |
| C-09 | P2 | Bloqueio por tentativas na página do robô 🔒 | R | em andamento: corrigido em branch `equipe/cara` `988e908` |
| C-10 | P2 | A atualização reinicia no meio da resposta | R | pendente |
| C-11 | P2 | Whisper e Kokoro não carregam | R | pendente |
| C-12 | P2 | Salvar troca voz e persona sem ninguém pedir | E | em andamento: corrigido em branch `equipe/cara` `20c37e5` |
| C-13 | P2 | Exibição de dados externos na página do robô 🔒 | E | em andamento: corrigido em branch `equipe/cara` `f2b15d5` |
| C-14 | P2 | Sem microfone no arranque, surda até reiniciar | E | pendente |
| C-15 | P2 | Laço de "Não entendi. Pode repetir?" | E/R | pendente |
| C-16 | P2 | A atualização não reinicia a ponte BLE | E | em andamento: corrigido em branch `equipe/cara` `c9091a7` |
| C-17 | P2 | A verificação de saúde não vê a face | E | em andamento: corrigido em branch `equipe/cara` `c9091a7` |
| C-18 | P2 | Ouvindo, ela olha para o lado | R | pendente |
| C-19 | P2 | Saltos de um quadro na animação | R | pendente |
| C-20 | P3 | Piscadas de acordar chegam atrasadas | R | pendente |
| C-21 | P3 | Gatilho corta palavras da pergunta | R | pendente |
| C-22 | P3 | Espera para reabrir o microfone nunca volta a 1 s | E | pendente |
| C-23 | P3 | Validar a configuração mexe no processo inteiro | E | pendente |
| C-24 | P3 | Cada aba da página gasta CPU do Pi | E | em andamento: corrigido em branch `equipe/cara` `ea14d7d` |
| C-25 | P3 | Privacidade do log de escuta (decisão do dono) | E | pendente |
| C-26 | P3 | `configurar-audio.sh` não reconhece a própria placa | E | pendente |
| C-27 | P3 | Contraste baixo e selo verde na página | R | pendente |

### IA (IA)

> [!warning] As notas do modelo valem menos do que parecem
> 64/72 e 48/56 são reais, mas o corretor aceita algumas respostas erradas (IA-05), houve uma rodada só (IA-06) e parte das perguntas está no treino (IA-07). O platô é plausível, não provado. Depois de corrigir o corretor, as notas novas não se comparam com as antigas.

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| IA-01 | P1 | Conta com o resultado junto sai errada | R | pendente |
| IA-02 | P1 | Resposta velha continua depois de nova pergunta (página e terminal) | R | pendente |
| IA-03 | P1 | "três" e "milhões" saem sem acento na voz local | R | pendente |
| IA-04 | P1 | Quem conta que foi ofendido leva bronca | R | pendente |
| IA-05 | P1 | O corretor da prova e da bateria aceita resposta errada | R | pendente |
| IA-06 | P2 | As notas não distinguem os modelos (uma rodada só) | E | pendente |
| IA-07 | P2 | Parte da prova e da bateria aparece no treino | R | pendente |
| IA-08 | P2 | O corte de laço mutila resposta certa | R | pendente |
| IA-09 | P2 | Falha ao aquecer mata a conversa até reiniciar | R | pendente |
| IA-10 | P2 | Erro do modelo suja a conversa e deixa silêncio | R | pendente |
| IA-11 | P2 | Histórico cheio começa por resposta sem pergunta | R | pendente |
| IA-12 | P2 | Leituras erradas de números na voz | R | pendente |
| IA-13 | P2 | Piada dispara sem ninguém pedir | R | pendente |
| IA-14 | P2 | IA de rede sem o modelo fica alternando (sem uso hoje) | R | pendente |
| IA-15 | P2 | Respostas prontas que a voz nunca alcança | R | pendente |
| IA-16 | P3 | `LLM_HISTORY=0` é aceito e a pergunta não chega ao modelo | R | pendente |
| IA-17 | P3 | Respostas prontas marcam gênero | E | pendente |
| IA-18 | P3 | Contagem de xingamentos não zera com a conversa | E | pendente |
| IA-19 | P3 | Linguagem neutra troca frase sobre outra pessoa | R | pendente |
| IA-20 | P3 | Contas com número muito pequeno ou muito grande | R | pendente |
| IA-21 | P3 | Telemetria pode trazer o nome do modelo errado | E | pendente |
| IA-22 | P3 | Caminhos antigos no script de treino | E | pendente |

### Nuvem e site (NUV)

| ID | Prioridade | Trabalho | Evidência | Status |
|---|---|---|---|---|
| NUV-01 | P2 | Paginação de eventos nunca avança | R | em andamento: corrigido em branch `equipe/nuvem` `a58f230` |
| NUV-02 | P2 | Evento com relógio adiantado congela o painel | R | em andamento: corrigido em branch `equipe/nuvem` `d84a8b8` |
| NUV-03 | P2 | Visitantes da mesma rede bloqueiam o app | R | em andamento: corrigido em branch `equipe/nuvem` `9166024` |
| NUV-04 | P2 | Demonstração aparece como dado real | R | em andamento: corrigido em branch `equipe/nuvem` `e40e39e` |
| NUV-05 | P2 | `--limpar` não basta, a demonstração volta | R | em andamento: corrigido em branch `equipe/nuvem` `258b780` |
| NUV-06 | P2 | Mensagem malformada derruba o ingestor | R/E | em andamento: corrigido em branch `equipe/nuvem` `83988e9` |
| NUV-07 | P2 | `ambiente-local.sh` sempre termina em falha | E | em andamento: corrigido em branch `equipe/nuvem` `19ba4eb` |
| NUV-08 | P2 | Resumo que falha é refeito a cada visita | R/H | em andamento: corrigido em branch `equipe/nuvem` `6a3144b` |
| NUV-09 | P2 | Logs dos contêineres sem teto | E | pendente |
| NUV-10 | P2 | Privacidade das rotas públicas (parte é decisão do dono) 🔒 | R | pendente |
| NUV-11 | P3 | Leitura ausente aparece como zero | R | em andamento: corrigido em branch `equipe/nuvem` `d8edeb2` |
| NUV-12 | P3 | Interface de rede vazia interrompe o painel | R | pendente |
| NUV-13 | P3 | Primeiro pedido falha depois de o banco reiniciar | R | em andamento: corrigido em branch `equipe/nuvem` `013a721` |
| NUV-14 | P3 | Banco fora e entrada ruim viram erro 500 | R | em andamento: corrigido em branch `equipe/nuvem` `d00b244` |
| NUV-15 | P3 | `publicar-site.sh` não reconhece a montagem atual | E | pendente |
| NUV-16 | P3 | Credenciais do túnel além do necessário 🔒 | E | pendente |
| NUV-17 | P3 | Banco sobe sem o ajuste de memória da imagem | E | pendente |
| NUV-18 | P3 | Instrução de schema pode apagar o histórico | E | pendente |
| NUV-19 | P3 | Variáveis do `.env` que não chegam à API | E | em andamento: corrigido em branch `equipe/nuvem` `4164375` |
| NUV-20 | P3 | Custo do limitador de pedidos 🔒 | R | em andamento: corrigido em branch `equipe/nuvem` `f48d6c2`, `9c28bba` |
| NUV-21 | P3 | Cabeçalhos de proteção do site 🔒 | E | pendente |
| NUV-22 | P3 | Documentação automática da API aberta | R | pendente |
| NUV-23 | P3 | Dependabot não cobre o ingestor nem os Dockerfiles | R | pendente |

## Decisões que dependem do dono

- AT-08: exigir pareamento ou PIN no BLE.
- AT-11: por quanto tempo guardar o histórico.
- APP-13: se conectar o celular pode trocar a IA do robô.
- IA: responder a hora certa e o que dizer quando o modelo falha.
- C-25: o que da escuta vai para o log.
- NUV-04 e NUV-10: mostrar demonstração no site público e com que precisão mostrar a posição.

## Status

`pendente` → `em andamento` → `em validacao` → `concluido`.

`em andamento` inclui o que está corrigido em branch e ainda não foi aprovado. `em validacao` é o que já está na `main` e aguarda aceite. `bloqueado`: explicar a dependência concreta.

Ao concluir, ligar commit ou PR, testes e resultado de aceite. Separar sempre: corrigido em branch, homologado em software, publicado e validado no robô. Compilar não basta para fechar um achado.

Fontes: relatórios internos da auditoria de 26/12 (app, corpo, nuvem, voz/rosto e IA) e `git log` das branches `equipe/*`.
