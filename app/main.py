"""
FastAPI application — AI Workout Generator.
Serves:
  GET  /               → HTML web UI
  GET  /health         → Health check
  POST /generate-workout → Generate a personalized workout plan
  GET  /plan/{plan_id} → Retrieve a saved plan
  GET  /plans           → List recent plans
  GET  /exercises      → Browse the exercise database
"""
import os
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi import Request
from app.models import WorkoutRequest, WorkoutPlan
from app.generator import generate_workout
from app.database import save_plan, get_plan, list_plans, log_request

# ── App setup ────────────────────────────────────────────────────────────────

app = FastAPI(
    title="AI Workout Generator",
    description="Open source AI-powered workout program generator",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).parent.parent
TEMPLATE_DIR = BASE_DIR / "app" / "templates"
STATIC_DIR = BASE_DIR / "app" / "static"

if TEMPLATE_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


# ── Middleware for request logging ────────────────────────────────────────────

@app.middleware("http")
async def log_requests(request: Request, call_next):
    response = await call_next(request)
    log_request(request.method, request.url.path, response.status_code)
    return response


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/health")
async def health():
    return {"status": "ok", "app": "ai-workout-generator"}


@app.get("/", response_class=HTMLResponse)
async def index():
    """Serve the HTML web UI."""
    template_path = TEMPLATE_DIR / "index.html"
    if template_path.exists():
        return template_path.read_text()
    # Fallback: inline HTML if template not found
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI Workout Generator</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body { font-family: system-ui, sans-serif; max-width: 680px; margin: 2rem auto; padding: 0 1rem; background: #0f1117; color: #e6edf3; }
            h1 { color: #58a6ff; }
            .card { background: #161b22; border: 1px solid #30363d; border-radius: 6px; padding: 1.5rem; margin: 1rem 0; }
            label { display: block; margin: 0.5rem 0 0.25rem; color: #8b949e; font-size: 0.9rem; }
            select, input, button { width: 100%; padding: 0.5rem; border-radius: 6px; border: 1px solid #30363d; background: #0d1117; color: #e6edf3; font-size: 1rem; box-sizing: border-box; }
            button { background: #238636; color: white; border: none; cursor: pointer; font-weight: bold; margin-top: 1rem; }
            button:hover { background: #2ea043; }
            .tag { display: inline-block; background: #21262d; border: 1px solid #30363d; border-radius: 20px; padding: 0.2rem 0.6rem; margin: 0.2rem; font-size: 0.85rem; }
            .day { background: #161b22; border: 1px solid #30363d; border-radius: 6px; padding: 1rem; margin: 0.5rem 0; }
            .exercise { padding: 0.5rem 0; border-bottom: 1px solid #21262d; }
            .exercise:last-child { border-bottom: none; }
            .rest { color: #8b949e; font-style: italic; }
            pre { background: #0d1117; padding: 1rem; border-radius: 6px; overflow-x: auto; font-size: 0.85rem; }
            .disclaimer { font-size: 0.8rem; color: #8b949e; border-top: 1px solid #30363d; margin-top: 1rem; padding-top: 0.5rem; }
            #result { display: none; }
        </style>
    </head>
    <body>
        <h1>🏋️ AI Workout Generator</h1>
        <p>Generate personalized workout programs — open source, self-hosted.</p>

        <div class="card">
            <label for="goal">Goal</label>
            <select id="goal">
                <option value="strength">💪 Strength — Low reps, heavy weight</option>
                <option value="hypertrophy" selected>📈 Hypertrophy — Muscle growth</option>
                <option value="weight_loss">🔥 Weight Loss — Fat burning</option>
                <option value="endurance">🏃 Endurance — Stamina building</option>
                <option value="general_fitness">⚖️ General Fitness — Balanced</option>
            </select>

            <label for="experience">Experience Level</label>
            <select id="experience">
                <option value="beginner">Beginner</option>
                <option value="intermediate" selected>Intermediate</option>
                <option value="advanced">Advanced</option>
            </select>

            <label for="days">Training Days per Week</label>
            <select id="days">
                <option value="1">1 day</option>
                <option value="2">2 days</option>
                <option value="3" selected>3 days</option>
                <option value="4">4 days</option>
                <option value="5">5 days</option>
                <option value="6">6 days</option>
                <option value="7">7 days</option>
            </select>

            <label for="equipment">Equipment Available</label>
            <select id="equipment" multiple size="5">
                <option value="barbell">Barbell</option>
                <option value="dumbbells">Dumbbells</option>
                <option value="cable_machine">Cable Machine</option>
                <option value="pull_up_bar">Pull-up Bar</option>
                <option value="bodyweight" selected>Bodyweight</option>
                <option value="bench">Bench</option>
                <option value="leg_press_machine">Leg Press</option>
                <option value="kettlebell">Kettlebell</option>
            </select>

            <button onclick="generate()">⚡ Generate My Workout Plan</button>
        </div>

        <div id="result"></div>

        <script>
            async function generate() {
                const btn = document.querySelector('button');
                btn.disabled = true;
                btn.textContent = 'Generating...';

                const equipment = Array.from(document.getElementById('equipment').selectedOptions).map(o => o.value);

                const payload = {
                    goal: document.getElementById('goal').value,
                    experience: document.getElementById('experience').value,
                    days_per_week: parseInt(document.getElementById('days').value),
                    equipment: equipment.length ? equipment : ['bodyweight'],
                    focus_areas: [],
                    injuries: []
                };

                try {
                    const res = await fetch('/generate-workout', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(payload)
                    });
                    const plan = await res.json();
                    render(plan);
                } catch(e) {
                    document.getElementById('result').innerHTML = '<p style="color:red">Error: ' + e.message + '</p>';
                }

                btn.disabled = false;
                btn.textContent = '⚡ Generate My Workout Plan';
            }

            function render(plan) {
                let html = '<div class="card"><h2>📋 Your ' + plan.days_per_week + '-Day Workout Plan</h2>';
                html += '<p><em>' + plan.overview + '</em></p>';
                html += '<p><strong>Goal:</strong> ' + plan.goal + ' &nbsp;|&nbsp; <strong>Level:</strong> ' + plan.experience + '</p>';

                for (const day of plan.days) {
                    if (day.is_rest) {
                        html += '<div class="day"><strong>Day ' + day.day_number + ': ' + day.day_label + '</strong> — <span class="rest">Rest Day</span>';
                        if (day.cardio) html += '<br>💡 ' + day.cardio;
                        html += '</div>';
                    } else {
                        html += '<div class="day"><strong>Day ' + day.day_number + ': ' + day.day_label + '</strong>';
                        if (day.periodization_hint) html += '<br><small>💡 ' + day.periodization_hint + '</small>';
                        for (const ex of day.exercises) {
                            html += '<div class="exercise">';
                            html += '<strong>' + ex.name + '</strong> — ' + ex.target_sets + ' × ' + ex.target_reps + ' reps';
                            html += ' <span class="tag">rest ' + ex.rest_seconds + 's</span>';
                            if (ex.rpe) html += ' <span class="tag">RPE ' + ex.rpe + '</span>';
                            if (ex.notes) html += '<br><small>' + ex.notes + '</small>';
                            html += '</div>';
                        }
                        if (day.cardio) html += '<div class="exercise">🏃 ' + day.cardio + '</div>';
                    }
                    html += '</div>';
                }

                if (plan.progression && plan.progression.length) {
                    html += '<h3>📈 Progression Suggestions</h3>';
                    for (const p of plan.progression) {
                        html += '<div class="exercise"><strong>' + p.exercise_name + '</strong>: ' + p.suggested_progression + '<br><small>' + p.reason + '</small></div>';
                    }
                }

                html += '<p class="disclaimer">' + plan.disclaimer + '</p>';
                html += '</div>';
                document.getElementById('result').innerHTML = html;
                document.getElementById('result').style.display = 'block';
                document.getElementById('result').scrollIntoView();
            }
        </script>
    </body>
    </html>
    """


@app.post("/generate-workout", response_model=WorkoutPlan)
async def create_workout(request: WorkoutRequest):
    """Generate a personalized workout plan."""
    if not request.equipment:
        request.equipment = ["bodyweight"]
    plan = generate_workout(request)
    plan_id = save_plan(plan)
    # Attach the saved ID to the response header
    return JSONResponse(
        content=plan.model_dump(mode="json"),
        headers={"X-Plan-ID": str(plan_id)},
    )


@app.get("/plans")
async def plans():
    """List recently saved workout plans."""
    rows = list_plans(limit=20)
    return [
        {
            "id": r["id"],
            "created_at": r["created_at"],
            "goal": r["goal"],
            "experience": r["experience"],
            "days_per_week": r["days_per_week"],
        }
        for r in rows
    ]


@app.get("/plan/{plan_id}", response_model=WorkoutPlan)
async def get_saved_plan(plan_id: int):
    """Retrieve a previously saved workout plan."""
    plan = get_plan(plan_id)
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    return plan


@app.get("/exercises")
async def exercises():
    """Browse the built-in exercise database."""
    from app.exercises import EXERCISES, MUSCLE_NAMES, EQUIPMENT_NAMES
    return {
        "count": len(EXERCISES),
        "exercises": EXERCISES,
        "muscle_names": MUSCLE_NAMES,
        "equipment_names": EQUIPMENT_NAMES,
    }


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
