<p align="center"><img src="assets/demo.gif" alt="ARA 1494 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1494 logo" width="120"></p>

# ARA 1494 — Quadro de Missões Futuras

**Missões futuras num quadro kanban honesto — do conceito ao pronto, com as partes difíceis à vista, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1494/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1494 organiza missões futuras por status — **conceito, financiada, construindo, testando, pronta** — em colunas kanban. Para cada quadro, calcula a contagem por coluna, os próximos lançamentos (com dias a partir de uma data de referência), a confiança média geral e por status, a parcela pronta e alertas honestos: **datas de lançamento vencidas, confiança baixa (abaixo de 50%), notas de status faltantes e missões lançando em até 180 dias com confiança frágil**. Missão sem nota honesta de status é sinalizada, não escondida.

- Dashboard escuro premium glass/neon (índigo `#818cf8`), cinco colunas de quadro de missões com cartões clicáveis, barras de confiança e busca
- Painel de detalhe da missão com a nota honesta de status, lista de alertas e faixa de próximos lançamentos
- Gráfico de missões por status gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI (`--lang en|pt|es`) + API JSON local, demo determinística offline

## Interface

![ARA 1494](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar localmente

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1494 demo
./bin/ara1494 --lang pt demo
./bin/ara1494 board exemplo/missions.json
./bin/ara1494 grafico assets/grafico.svg
./bin/ara1494 serve   # http://127.0.0.1:14940
make check
```

## Demo determinística

Missões fictícias, data de referência fixa 2026-12-18:

```text
ARA 1494 — Quadro de Missões Futuras (demo, referência 2026-12-18)
[Conceito] (2)
  - Quiet Comet Rendezvous     2030-04-18   44%  Comet
  - Tidewater Orbiter          2031-06-10   38%  Europa
[Pronta] (2)
  - Harbor Station Module      2027-01-20   92%  Low Earth orbit
  - Polar Beacon               2027-05-06   88%  Lunar north pole
10 missões · confiança média 66% · prontas 20% · próximo lançamento 2027-01-20 · 5 alertas honestos
```

Os cinco alertas são o ponto: a Solstice Sail está vencida e abaixo de 50% de confiança, a Tidewater Orbiter está em 38% e a Quiet Comet Rendezvous tem confiança baixa e nenhuma nota de status.

## Exemplo de entrada

Veja [`exemplo/missions.json`](exemplo/missions.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Cada missão tem `name`, `target`, `agency`, `status` (`concept|funded|building|testing|ready`), `launch` (`YYYY-MM-DD`), `confidence` (0–100) e uma `note` honesta.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1494","porta":14940}` |
| GET | `/api/demo` | quadro demo determinístico |
| POST | `/api/board` | analisa `{"missions":[...],"reference_date":"2026-12-18"}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

Os testes cobrem colunas/contagens, médias de confiança, próximos lançamentos, cada tipo de alerta, erros de validação, a API HTTP e os três idiomas (mesmas chaves i18n em EN/PT/ES, seletor visível, três READMEs linkados).

## Privacidade

Roda só em `127.0.0.1:14940`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Este é um quadro local das missões que **você** fornece, com dados fictícios na demo. A confiança é o que você registra; a ferramenta expõe datas vencidas, confiança baixa e notas faltantes, mas **não** verifica cronograma, orçamento nem prontidão de nenhuma agência espacial real.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
