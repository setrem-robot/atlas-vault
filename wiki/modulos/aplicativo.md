---
title: "Aplicativo — controle e informações"
tipo: modulo
estado_documental: revisado
atualizado: 2026-12-26
tags:
  - atlas
  - modulo
---

# Aplicativo — controle e informações

**Pasta:** `app` · **Repo:** `aplicativo` · **Versão declarada:** `1.3.0+18` (release de 04/12, com patch OTA 2 de 05/12). Conferido no código `0b418e3` em 26/12/2026.

## Organização

| Pasta/arquivo em `lib` | Responsabilidade |
|---|---|
| `main.dart`, `app/theme.dart`, `app/versao.dart` | Entrada, aparência e versão visível |
| `screens/connectScreen.dart` | Descoberta e conexão BLE; acesso à telemetria |
| `screens/controlScreen.dart` | Direcional, switch de IA e desconexão |
| `screens/telemetriaScreen.dart` | Abas Agora, Trajeto, Histórico e Eventos |
| `screens/rotaSeguraScreen.dart` | Planejamento de caminho e envio |
| `screens/ajustesApiScreen.dart` | Endereço e token da API |
| `services/robotConnection.dart` | Transporte BLE, repetição, modo de IA e envio de rota |
| `services/telemetryApi.dart` | Acesso HTTP e configuração persistida |
| `services/rotaStore.dart`, `services/filtroStore.dart` | Rota e filtros guardados no aparelho |
| `services/atualizacao.dart` | Checagem de patch OTA |
| `models/robotCommand.dart` | Comandos compactos |
| `models/telemetria.dart`, `models/rotaSegura.dart`, `models/filtro.dart`, `models/iaModo.dart` | Telemetria, rota, filtros e modo de IA |
| `widgets` | Direcional, mapas, frescor do dado, gráficos e painéis |

## Funcionalidades e limites

O controle BLE é independente da internet. A visualização remota usa API e pode consultar histórico com o robô desligado. A parada depende de soltar/cancelar o botão e do vigia no serviço de motores. A rota é desenhada, salva e enviada em mensagens `inicio`, `ponto`, `fim`; isso não faz o robô percorrê-la autonomamente.

O projeto contém pastas Android, iOS, Linux, Windows, macOS e web, mas a presença de uma pasta de plataforma não comprova validação do BLE em todas elas. O alvo declarado é Android/iOS; a esteira de distribuição atual cobre Android.

## Telemetria ao vivo (04/12)

As abas se atualizam sozinhas: Agora 5 s, Eventos 10 s, Trajeto 15 s, Histórico 30 s (`widgets/carregando.dart`). Há cartões e gráficos de Escuta e IA. Essas telas foram vistas com dados de demonstração; o Pi ainda não publica esses dois tipos.

## Defeitos conhecidos

A auditoria de 26/12 achou 25 pontos por leitura do código, sem rodar teste. Os que afetam direção: AT-01 (movimento volta depois do STOP), APP-01, APP-02 e APP-03. Ainda sem correção. Lista em [[wiki/planejamento/prioridades#Aplicativo (APP)|Prioridades]].

## Atualização 2026-09-21 — switch de IA e release 1.2.4+11

- **Switch IA Local / IA Nuvem** na tela de controle: `models/iaModo.dart` (enum; o `code` é contrato com o robô), `RobotConnection.setIaModo` manda `{"tipo":"ia","modo":…}` pela ponte BLE, guarda em `SharedPreferences` e reenvia ao conectar. O widget é um `Switch` **de texto, sem ícone** de propósito (ver distribuição). Ver [[wiki/api/contrato-mqtt]] e [[wiki/modulos/roboteye]].
- **Release `1.2.4+11`** (APK): https://github.com/setrem-robot/aplicativo/releases/tag/v1.2.4%2B11 — precisa ser instalado uma vez.

## Distribuição

O workflow `deploy.yml` integra Shorebird. Alteração em Dart pode ser entregue por patch; **ícone/asset novo, pacote nativo ou versão nova exigem release** (APK). **Achado em 21/09:** o patch OTA vinha **falhando desde 16/09** — a feature de telemetria daquele dia adicionou ícones e mudou a fonte `MaterialIcons` (tree-shaking), o que patch não pode fazer, mas nenhuma release foi cortada; o workflow "Deploy" ficou vermelho em silêncio e nada chegou aos celulares por OTA nesse intervalo. Corrigido cortando a release `1.2.4+11`, que re-sincroniza a base dos patches. **Lição:** conferir a execução do workflow "Deploy" após todo push do app; adicionar ícone novo obriga release. Não confiar em "patch OTA" sem ver o run verde.

Configuração salva pelo usuário prevalece sobre valores padrão da build. O app pode continuar apontando a uma API antiga após atualizar; revisar Ajustes antes de atribuir a falha ao código.

## Testes e continuidade

São 71 testes (registro de 05/12): comando, direcional, telemetria, filtros, rota, modo de IA e atualização das telas. `send` e a queda de conexão **não têm teste**. Verificar com `flutter analyze` e `flutter test`; o `deploy.yml` publica sem rodar nenhum dos dois (AT-15).

**Cuidado:** push na `main` do app publica nos celulares. Só mudança em `.md` e arquivos do Git fica de fora.

Próxima melhoria: retorno claro de conexão/recepção/execução, ensaios de desconexão e dados reais no mapa. [[wiki/planejamento/plano-do-projeto]] · [[wiki/api/contrato-mqtt]].

## Fontes e conferência

- [app/ARQUITETURA.md](https://github.com/setrem-robot/aplicativo/blob/0b418e32684b4b6503c750fdcec5ca5ba45e8336/ARQUITETURA.md)
- [app/README.md](https://github.com/setrem-robot/aplicativo/blob/0b418e32684b4b6503c750fdcec5ca5ba45e8336/README.md)
- [app/.github/workflows/deploy.yml](https://github.com/setrem-robot/aplicativo/blob/0b418e32684b4b6503c750fdcec5ca5ba45e8336/.github/workflows/deploy.yml)
- [app/lib/services/robotConnection.dart](https://github.com/setrem-robot/aplicativo/blob/0b418e32684b4b6503c750fdcec5ca5ba45e8336/lib/services/robotConnection.dart)

---
[[INICIO|Início]] · [[wiki/meta/fontes|Fontes e limites da documentação]]
