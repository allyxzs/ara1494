<p align="center"><img src="assets/demo.gif" alt="ARA 1494 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1494 logo" width="120"></p>

# ARA 1494 — Tablero de Misiones Futuras

**Misiones futuras en un tablero kanban honesto — del concepto a lista, con las partes difíciles a la vista, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1494/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1494 organiza misiones futuras por estado — **concepto, financiada, construyendo, probando, lista** — en columnas kanban. Para cada tablero calcula el conteo por columna, los próximos lanzamientos (con días desde una fecha de referencia), la confianza media general y por estado, la fracción lista y alertas honestas: **fechas de lanzamiento vencidas, confianza baja (por debajo del 50%), notas de estado faltantes y misiones que lanzan en 180 días con confianza frágil**. Una misión sin nota honesta de estado se señala, no se esconde.

- Panel oscuro premium glass/neón (índigo `#818cf8`), cinco columnas de tablero de misiones con tarjetas clicables, barras de confianza y búsqueda
- Panel de detalle de la misión con la nota honesta de estado, lista de alertas y franja de próximos lanzamientos
- Gráfico de misiones por estado generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI (`--lang en|pt|es`) + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1494](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1494 demo
./bin/ara1494 --lang es demo
./bin/ara1494 board exemplo/missions.json
./bin/ara1494 grafico assets/grafico.svg
./bin/ara1494 serve   # http://127.0.0.1:14940
make check
```

## Demo determinista

Misiones ficticias, fecha de referencia fija 2026-12-18:

```text
ARA 1494 — Tablero de Misiones Futuras (demo, referencia 2026-12-18)
[Concepto] (2)
  - Quiet Comet Rendezvous     2030-04-18   44%  Comet
  - Tidewater Orbiter          2031-06-10   38%  Europa
[Lista] (2)
  - Harbor Station Module      2027-01-20   92%  Low Earth orbit
  - Polar Beacon               2027-05-06   88%  Lunar north pole
10 misiones · confianza media 66% · listas 20% · próximo lanzamiento 2027-01-20 · 5 alertas honestas
```

Las cinco alertas son el punto: Solstice Sail está vencida y por debajo del 50% de confianza, Tidewater Orbiter está en 38% y Quiet Comet Rendezvous tiene confianza baja y ninguna nota de estado.

## Ejemplo de entrada

Ver [`exemplo/missions.json`](exemplo/missions.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Cada misión tiene `name`, `target`, `agency`, `status` (`concept|funded|building|testing|ready`), `launch` (`YYYY-MM-DD`), `confidence` (0–100) y una `note` honesta.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1494","porta":14940}` |
| GET | `/api/demo` | tablero demo determinista |
| POST | `/api/board` | analiza `{"missions":[...],"reference_date":"2026-12-18"}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

Las pruebas cubren columnas/conteos, medias de confianza, próximos lanzamientos, cada tipo de alerta, errores de validación, la API HTTP y los tres idiomas (mismas claves i18n en EN/PT/ES, selector visible, tres READMEs enlazados).

## Privacidad

Corre solo en `127.0.0.1:14940`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Este es un tablero local de las misiones que **tú** aportas, con datos ficticios en la demo. La confianza es lo que registras; la herramienta expone fechas vencidas, confianza baja y notas faltantes, pero **no** verifica el cronograma, el presupuesto ni la preparación de ninguna agencia espacial real.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
