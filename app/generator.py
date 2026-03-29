"""
Core workout generation logic.
Takes a WorkoutRequest and returns a structured WorkoutPlan.
"""
import random
from app.exercises import (
    EXERCISES,
    filter_exercises,
    get_exercise_by_id,
    MUSCLE_NAMES,
    EQUIPMENT_NAMES,
)
from app.models import (
    WorkoutRequest,
    WorkoutPlan,
    WorkoutDay,
    ExerciseAssignment,
    ProgressionSuggestion,
    ExperienceLevel,
    WorkoutGoal,
)

# ── Helper constants ────────────────────────────────────────────────────────

DIFFICULTY_MAP = {
    "beginner": "beginner",
    "intermediate": "intermediate",
    "advanced": "advanced",
}

GOAL_CONFIG = {
    "strength": {
        "sets_range": (3, 5),
        "reps_range": (1, 6),
        "rest_seconds": (120, 180),
        "rpe": 8,
        "overview": (
            "Strength-focused program using low-rep heavy compound movements. "
            "Progressive overload is the primary driver of adaptation."
        ),
        "compound_priority": True,
    },
    "hypertrophy": {
        "sets_range": (3, 5),
        "reps_range": (6, 12),
        "rest_seconds": (60, 90),
        "rpe": 7,
        "overview": (
            "Muscle-growth program emphasizing time under tension, mechanical "
            "tension, and metabolic stress across moderate rep ranges."
        ),
        "compound_priority": True,
    },
    "weight_loss": {
        "sets_range": (3, 4),
        "reps_range": (10, 15),
        "rest_seconds": (45, 60),
        "rpe": 6,
        "overview": (
            "Caloric-deficit program combining resistance training with "
            "compound movements and HIIT-style conditioning to preserve "
            "muscle while burning fat."
        ),
        "compound_priority": True,
    },
    "endurance": {
        "sets_range": (2, 3),
        "reps_range": (12, 20),
        "rest_seconds": (30, 45),
        "rpe": 5,
        "overview": (
            "Endurance-focused program with higher rep ranges, shorter rest "
            "periods, and optional cardio to build muscular and cardiovascular "
            "stamina."
        ),
        "compound_priority": True,
    },
    "general_fitness": {
        "sets_range": (3, 4),
        "reps_range": (8, 12),
        "rest_seconds": (60, 90),
        "rpe": 7,
        "overview": (
            "Well-rounded program covering all major movement patterns to "
            "improve strength, endurance, and mobility across the body."
        ),
        "compound_priority": True,
    },
}

EXP_SETS_BONUS = {
    "beginner": 0,
    "intermediate": 1,
    "advanced": 2,
}

EXP_EXERCISE_COUNT = {
    "beginner": 3,   # exercises per day
    "intermediate": 4,
    "advanced": 5,
}

# ── Muscles needed for each push/pull/legs subcategory ─────────────────────

PUSH_PRIMARY = ["chest", "front_delts", "side_delts", "triceps"]
PUSH_SECONDARY = ["upper_chest", "lower_chest", "rear_delts", "lats"]

PULL_PRIMARY = ["lats", "rhomboids", "biceps", "rear_delts", "traps"]
PULL_SECONDARY = ["chest", "front_delts", "forearms"]

LEGS_PRIMARY = ["quads", "hamstrings", "glutes"]
LEGS_SECONDARY = ["calves", "lower_back", "core", "hip_flexors"]

CORE_MUSCLES = ["core", "obliques", "transverse_abdominis", "lower_back"]


def _rep_string(lo: int, hi: int) -> str:
    return f"{lo}-{hi}"


def _choose_exercises(
    muscles: list[str],
    equipment: list[str],
    difficulty: str,
    count: int,
    already_used: set[int],
) -> list[dict]:
    """Pick 'count' unique exercises matching muscles + equipment + difficulty."""
    candidates = filter_exercises(
        equipment=equipment,
        muscles=muscles,
        max_difficulty=difficulty,
    )
    candidates = [e for e in candidates if e["id"] not in already_used]
    if not candidates:
        candidates = filter_exercises(
            equipment=equipment,
            max_difficulty=difficulty,
        )
        candidates = [e for e in candidates if e["id"] not in already_used]
    if not candidates:
        return []
    # Prioritize exercises that hit multiple target muscles
    scored = []
    for e in candidates:
        hits = sum(1 for m in muscles if m in e["muscles_primary"])
        scored.append((hits, random.random(), e))
    scored.sort(reverse=True)
    return [e for _, _, e in scored[:count]]


def _build_day(
    day_num: int,
    label: str,
    muscles: list[str],
    equipment: list[str],
    difficulty: str,
    goal: str,
    already_used: set[int],
    cardio: str | None = None,
    rest: bool = False,
    notes: str | None = None,
) -> WorkoutDay:
    cfg = GOAL_CONFIG[goal]
    sets_lo, sets_hi = cfg["sets_range"]
    reps_lo, reps_hi = cfg["reps_range"]
    rest_lo, rest_hi = cfg["rest_seconds"]
    rpe = cfg["rpe"]

    # Count adjustments by experience
    exercise_count = EXP_EXERCISE_COUNT.get(difficulty, 4)
    sets_offset = EXP_SETS_BONUS.get(difficulty, 0)

    exercises = []
    if not rest:
        chosen = _choose_exercises(
            muscles, equipment, difficulty, exercise_count, already_used
        )
        for e in chosen:
            already_used.add(e["id"])
            sets = random.randint(sets_lo, sets_hi) + sets_offset
            reps = _rep_string(reps_lo, reps_hi)
            rest_s = random.randint(rest_lo, rest_hi)
            exercises.append(
                ExerciseAssignment(
                    name=e["name"],
                    target_sets=sets,
                    target_reps=reps,
                    rest_seconds=rest_s,
                    rpe=rpe,
                    notes=e["instructions"][:80] + "..."
                    if e.get("instructions")
                    else None,
                    category=e.get("category"),
                )
            )

    return WorkoutDay(
        day_number=day_num,
        day_label=label,
        is_rest=rest,
        exercises=exercises,
        cardio=cardio,
        notes=notes,
        periodization_hint=_periodization_hint(goal, day_num),
    )


def _periodization_hint(goal: str, day_num: int) -> str:
    hints = {
        "strength": (
            f"Day {day_num}: Focus onBar speed — explode up, control the eccentric. "
            "If RPE < 7 by set 3, add 2.5 kg next session."
        ),
        "hypertrophy": (
            f"Day {day_num}: Aim for near-failure on last set (RPE 9-10). "
            "UseMind-muscle connection — feel the target muscle throughout."
        ),
        "weight_loss": (
            f"Day {day_num}: Keep rest short. If heart rate drops below 120 bpm "
            "between sets, add 10 burpees or jumping jacks as active recovery."
        ),
        "endurance": (
            f"Day {day_num}: Pace yourself — you should be able to speak in sentences. "
            "Reduce weight if form degrades significantly."
        ),
        "general_fitness": (
            f"Day {day_num}: Balanced effort — challenge yourself without overreaching. "
            "Consistency beats intensity for general fitness goals."
        ),
    }
    return hints.get(goal, "")


def _build_progression_suggestions(
    days: list[WorkoutDay], goal: str, difficulty: str
) -> list[ProgressionSuggestion]:
    suggestions = []
    for day in days:
        if day.is_rest:
            continue
        for ex in day.exercises[:2]:
            if goal == "strength":
                suggestions.append(
                    ProgressionSuggestion(
                        exercise_name=ex.name,
                        current_load="Find current 6-RM",
                        suggested_progression="Add 2.5 kg (upper body) or 5 kg (lower body) when you hit all sets",
                        reason="Linear progression is the foundation of strength gains.",
                    )
                )
            elif goal == "hypertrophy":
                suggestions.append(
                    ProgressionSuggestion(
                        exercise_name=ex.name,
                        current_load="Find current 10-RM",
                        suggested_progression="Add volume first (extra set), then add load",
                        reason="Hypertrophy responds best to progressive volume, then progressive tension.",
                    )
                )
            elif goal == "weight_loss":
                suggestions.append(
                    ProgressionSuggestion(
                        exercise_name=ex.name,
                        current_load="Use a load you can do easily",
                        suggested_progression="Maintain load but reduce rest to 30-45 seconds between sets",
                        reason="Fat loss benefits from metabolic stress with shorter rest periods.",
                    )
                )
            elif goal == "endurance":
                suggestions.append(
                    ProgressionSuggestion(
                        exercise_name=ex.name,
                        current_load="Use moderate load",
                        suggested_progression="Increase reps per set before adding load (aim for 20-rep sets)",
                        reason="Build rep capacity first to improve muscular endurance.",
                    )
                )
            else:
                suggestions.append(
                    ProgressionSuggestion(
                        exercise_name=ex.name,
                        current_load="Find a moderate load",
                        suggested_progression="Alternate between adding load and adding reps each week",
                        reason="General fitness improves through varied progressive overload.",
                    )
                )
        break  # One suggestion per non-rest day is enough for the MVP
    return suggestions


def generate_workout(request: WorkoutRequest) -> WorkoutPlan:
    """
    Generate a personalized weekly workout plan.
    """
    goal = request.goal
    difficulty = request.experience
    equipment = request.equipment if request.equipment else ["bodyweight"]
    days_per_week = request.days_per_week
    focus = request.focus_areas

    cfg = GOAL_CONFIG[goal]
    overview = cfg["overview"]

    days: list[WorkoutDay] = []
    used_ids: set[int] = set()

    # ── 3 days/week ─────────────────────────────────────────────────────────
    if days_per_week == 3:
        templates = [
            ("Push", PUSH_PRIMARY, "Upper body pushing: chest, shoulders, triceps."),
            ("Pull", PULL_PRIMARY, "Upper body pulling: back, biceps, rear delts."),
            ("Legs & Core", LEGS_PRIMARY + CORE_MUSCLES, "Quads, hamstrings, glutes, and core."),
        ]
        for i, (label, muscles, notes) in enumerate(templates, 1):
            cardio = "20 min moderate cardio" if goal == "weight_loss" else None
            days.append(
                _build_day(
                    i, label, muscles, equipment, difficulty, goal, used_ids, cardio=cardio, notes=notes
                )
            )

    # ── 4 days/week ─────────────────────────────────────────────────────────
    elif days_per_week == 4:
        templates = [
            ("Push A", PUSH_PRIMARY[:3], "Chest and shoulders focus."),
            ("Pull A", PULL_PRIMARY[:3], "Back and biceps focus."),
            ("Push B", PUSH_PRIMARY[2:] + ["triceps"], "Shoulders and triceps focus."),
            ("Legs & Core", LEGS_PRIMARY + CORE_MUSCLES, "Lower body and core."),
        ]
        for i, (label, muscles, notes) in enumerate(templates, 1):
            days.append(
                _build_day(i, label, muscles, equipment, difficulty, goal, used_ids, notes=notes)
            )

    # ── 5 days/week ─────────────────────────────────────────────────────────
    elif days_per_week == 5:
        templates = [
            ("Push", PUSH_PRIMARY, "Chest, shoulders, triceps."),
            ("Pull", PULL_PRIMARY, "Back, biceps, rear delts."),
            ("Legs A", ["quads", "glutes"], "Quad-dominant lower body."),
            ("Pull B", ["lats", "rhomboids", "biceps", "rear_delts"], "Back thickness and arm development."),
            ("Legs B", ["hamstrings", "glutes", "calves"], "Hamstring-dominant lower body + calves."),
        ]
        for i, (label, muscles, notes) in enumerate(templates, 1):
            days.append(
                _build_day(i, label, muscles, equipment, difficulty, goal, used_ids, notes=notes)
            )

    # ── 2 days/week ─────────────────────────────────────────────────────────
    elif days_per_week == 2:
        templates = [
            ("Full Body A", PUSH_PRIMARY + PULL_PRIMARY[:2] + LEGS_PRIMARY[:1], "Full body session — compound focus."),
            ("Full Body B", PUSH_PRIMARY[1:] + PULL_PRIMARY[2:4] + LEGS_PRIMARY[1:], "Full body session — different angles."),
        ]
        for i, (label, muscles, notes) in enumerate(templates, 1):
            days.append(
                _build_day(i, label, muscles, equipment, difficulty, goal, used_ids, notes=notes)
            )

    # ── 1 day/week ──────────────────────────────────────────────────────────
    elif days_per_week == 1:
        all_muscles = PUSH_PRIMARY + PULL_PRIMARY[:2] + LEGS_PRIMARY[:2]
        days.append(
            _build_day(
                1,
                "Full Body",
                all_muscles,
                equipment,
                difficulty,
                goal,
                used_ids,
                notes="Single full-body session this week. Focus on big compound movements.",
            )
        )

    # ── 6-7 days: add active recovery ──────────────────────────────────────
    elif days_per_week >= 6:
        templates = [
            ("Push", PUSH_PRIMARY, "Chest, shoulders, triceps."),
            ("Pull", PULL_PRIMARY, "Back, biceps, rear delts."),
            ("Legs A", ["quads", "glutes"], "Quad-dominant."),
            ("Pull B", ["lats", "rhomboids", "biceps", "rear_delts"], "Back thickness."),
            ("Legs B", ["hamstrings", "glutes", "calves"], "Hamstring-dominant + calves."),
            ("Upper Body Volume", PUSH_PRIMARY + PULL_PRIMARY[:2], "Extra volume for upper body."),
        ]
        for i, (label, muscles, notes) in enumerate(templates[:6], 1):
            days.append(
                _build_day(i, label, muscles, equipment, difficulty, goal, used_ids, notes=notes)
            )
        if days_per_week == 7:
            days.append(
                WorkoutDay(
                    day_number=7,
                    day_label="Active Recovery",
                    is_rest=False,
                    exercises=[],
                    cardio="30 min light cardio (walk, swim, cycling)",
                    notes="Light movement only — mobility, stretching, or very easy cardio.",
                    periodization_hint="Recovery week: keep intensity low to allow supercompensation.",
                )
            )

    # Add rest days based on goal
    rest_days: list[WorkoutDay] = []
    rest_count = max(0, 7 - days_per_week)
    for i in range(1, 8):
        if all(d.day_number != i for d in days) and rest_count > 0:
            rest_days.append(
                WorkoutDay(
                    day_number=i,
                    day_label="Rest & Recovery",
                    is_rest=True,
                    exercises=[],
                    cardio="Optional: light walk, mobility work, stretching",
                    notes="Rest is when your muscles grow. Sleep 7-9 hours.",
                )
                if rest_count > 0
                else None
            )
            rest_count -= 1

    # Sort all days by day_number
    all_days = sorted(days + [d for d in rest_days if d], key=lambda d: d.day_number)

    progression = _build_progression_suggestions(days, goal, difficulty)

    return WorkoutPlan(
        goal=goal,
        experience=difficulty,
        days_per_week=days_per_week,
        overview=overview,
        days=all_days,
        progression=progression,
    )
