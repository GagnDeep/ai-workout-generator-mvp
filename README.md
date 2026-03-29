# AI Workout Generator

**Open source AI-powered workout program generator.** Enter your goal, experience level, and available equipment — get a personalized weekly training plan instantly.

> No subscriptions. No data harvesting. Self-host it anywhere.

---

## Features

- **🎯 Goal-based generation** — Strength, hypertrophy, weight loss, endurance, or general fitness
- **📊 Experience-aware programming** — Beginner through advanced periodization
- **🏋️ 65+ built-in exercises** — Every major movement pattern, fully documented
- **⚙️ Equipment-aware** — Works with whatever you have (barbell, dumbbells, cables, bodyweight)
- **🧠 Real workout programming logic** — Not just random exercise selection; includes periodization hints, rest day placement, progression suggestions
- **🌐 Web UI + REST API** — Generate plans in browser or integrate into any workflow
- **📱 CLI client** — Script-friendly generation from the terminal
- **💾 SQLite persistence** — All generated plans are saved and retrievable
- **🆓 Free & open** — MIT licensed

---

## Quick Start

### 1 — Install dependencies

```bash
pip install -r requirements.txt
```

### 2 — Run the server

```bash
uvicorn app.main:app --reload --port 8000
```

### 3 — Open the Web UI

```
http://localhost:8000
```

Or use the CLI:

```bash
python cli.py generate --goal hypertrophy --experience intermediate --days 4
```

---

## API

### `POST /generate-workout`

Generate a personalized workout plan.

**Request body:**

```json
{
  "goal": "hypertrophy",
  "experience": "intermediate",
  "days_per_week": 4,
  "equipment": ["barbell", "dumbbells", "cable_machine", "bodyweight"],
  "focus_areas": [],
  "injuries": []
}
```

**Goals:** `strength`, `hypertrophy`, `weight_loss`, `endurance`, `general_fitness`
**Experience:** `beginner`, `intermediate`, `advanced`

**Response:** Full `WorkoutPlan` object (see schema below).

**Example:**

```bash
curl -X POST http://localhost:8000/generate-workout \
  -H "Content-Type: application/json" \
  -d '{"goal":"strength","experience":"intermediate","days_per_week":3,"equipment":["barbell","dumbbells"]}'
```

### `GET /plans`

List all saved workout plans (ID, date, goal, level, days).

### `GET /plan/{plan_id}`

Retrieve a previously saved plan by ID.

### `GET /exercises`

Browse the built-in exercise database (65+ exercises).

### `GET /health`

Health check endpoint.

---

## Response Schema

### `WorkoutPlan`

| Field | Type | Description |
|---|---|---|
| `goal` | string | Primary training goal |
| `experience` | string | Training experience level |
| `days_per_week` | int | Training frequency |
| `overview` | string | Plain-English description of the program |
| `days` | `WorkoutDay[]` | List of 7 day objects (training + rest) |
| `progression` | `ProgressionSuggestion[]` | AI-generated progression advice |
| `disclaimer` | string | Safety disclaimer |

### `WorkoutDay`

| Field | Type | Description |
|---|---|---|
| `day_number` | int | Day 1-7 |
| `day_label` | string | e.g. "Push Day", "Rest & Recovery" |
| `is_rest` | bool | True if this is a rest day |
| `exercises` | `ExerciseAssignment[]` | List of exercises |
| `cardio` | string \| null | Optional cardio prescription |
| `periodization_hint` | string \| null | Training tip for this day |

### `ExerciseAssignment`

| Field | Type | Description |
|---|---|---|
| `name` | string | Exercise name |
| `target_sets` | int | Number of sets |
| `target_reps` | string | Rep prescription (e.g. "8-12") |
| `rest_seconds` | int | Rest between sets |
| `rpe` | int \| null | Rate of Perceived Exertion (1-10) |
| `notes` | string \| null | Brief cuing/instructions |
| `category` | string \| null | Movement category |

---

## CLI Usage

```bash
# Generate a plan
python cli.py generate --goal strength --experience advanced --days 5 --equipment barbell,dumbbells

# Generate a plan (minimum args)
python cli.py generate --goal hypertrophy --days 3

# List saved plans
python cli.py list

# View a saved plan
python cli.py get 1

# Browse exercise database
python cli.py exercises
python cli.py exercises --search chest
```

---

## Architecture

```
app/
  main.py       — FastAPI app (routes, web UI, middleware)
  models.py     — Pydantic request/response schemas
  generator.py  — Workout generation logic (periodization, exercise selection)
  exercises.py  — Built-in exercise database (65+ exercises)
  database.py   — SQLite persistence layer
  templates/    — HTML templates (optional)
  static/       — CSS, JS assets (optional)
cli.py          — CLI client
requirements.txt
```

---

## Tech Stack

- **Python 3.12+**
- **FastAPI** — Async web framework
- **Pydantic v2** — Data validation
- **SQLite** — Zero-config persistence
- **httpx** — HTTP client (for future integrations)

---

## Roadmap

- [ ] wger.de API integration for expanded exercise database
- [ ] User profiles with persistent preferences
- [ ] Workout logging and tracking
- [ ] Export to PDF/printable format
- [ ] Docker Compose deployment
- [ ] Local LLM integration (Ollama) for AI features without external APIs
- [ ] Mobile-responsive UI improvements
- [ ] Exercise video links (YouTube)
- [ ] Program periodization (weekly/deload cycling)

---

## Contributing

Contributions welcome! Please read the code, follow existing patterns, and submit a PR.

For new exercises, add entries to `app/exercises.py` following the existing schema.

---

## License

MIT License. See [LICENSE](LICENSE).
