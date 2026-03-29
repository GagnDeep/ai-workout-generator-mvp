#!/usr/bin/env python3
"""
CLI client for the AI Workout Generator API.
Usage:
    python cli.py generate --goal hypertrophy --experience intermediate --days 4
    python cli.py generate --goal strength --days 3 --equipment barbell dumbbells
    python cli.py list
    python cli.py get <plan_id>
"""
import argparse
import json
import sys
import urllib.request
import urllib.error
from pathlib import Path

BASE_URL = "http://localhost:8000"


def _post(path: str, payload: dict) -> dict:
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        data=data,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read()), resp.headers.get("X-Plan-ID")
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"❌ HTTP {e.code}: {body}", file=sys.stderr)
        sys.exit(1)


def _get(path: str) -> dict:
    req = urllib.request.Request(f"{BASE_URL}{path}")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        print(f"❌ HTTP {e.code}", file=sys.stderr)
        sys.exit(1)


def cmd_generate(args) -> None:
    equipment = args.equipment.split(",") if args.equipment else ["bodyweight"]
    payload = {
        "goal": args.goal,
        "experience": args.experience,
        "days_per_week": args.days,
        "equipment": equipment,
        "focus_areas": [],
        "injuries": [],
    }
    plan, plan_id = _post("/generate-workout", payload)
    print(f"\n🏋️  {plan['days_per_week']}-Day {plan['goal'].title()} Workout Plan")
    print(f"   Experience: {plan['experience']}  |  Saved as plan #{plan_id}\n")
    print(f"Overview: {plan['overview']}\n")
    print("─" * 60)
    for day in plan["days"]:
        if day["is_rest"]:
            print(f"\n  Day {day['day_number']}: {day['day_label']} — Rest Day")
            if day.get("cardio"):
                print(f"  → {day['cardio']}")
        else:
            print(f"\n  Day {day['day_number']}: {day['day_label']}")
            if day.get("periodization_hint"):
                print(f"  💡 {day['periodization_hint']}")
            for ex in day["exercises"]:
                rpe_str = f" RPE {ex['rpe']}" if ex.get("rpe") else ""
                print(
                    f"    • {ex['name']}  {ex['target_sets']}×{ex['target_reps']}"
                    f"  rest:{ex['rest_seconds']}s{rpe_str}"
                )
            if day.get("cardio"):
                print(f"    🏃 {day['cardio']}")
    if plan.get("progression"):
        print(f"\n  📈 Progression")
        for p in plan["progression"]:
            print(f"    • {p['exercise_name']}: {p['suggested_progression']}")
    print(f"\n{'─' * 60}")
    print(f"⚠️  {plan['disclaimer']}")


def cmd_list(args) -> None:
    plans = _get("/plans")
    if not plans:
        print("No saved plans found.")
        return
    print(f"{'ID':<6} {'Date':<26} {'Goal':<15} {'Level':<12} {'Days'}")
    print("─" * 65)
    for p in plans:
        created = p["created_at"][:26]
        print(
            f"{p['id']:<6} {created:<26} {p['goal']:<15} "
            f"{p['experience']:<12} {p['days_per_week']}"
        )


def cmd_get(args) -> None:
    plan = _get(f"/plan/{args.plan_id}")
    print(f"\n🏋️  Plan #{args.plan_id}: {plan['days_per_week']}-Day {plan['goal'].title()}")
    print(f"   Experience: {plan['experience']}\n")
    for day in plan["days"]:
        if day["is_rest"]:
            print(f"\n  Day {day['day_number']}: {day['day_label']} — Rest Day")
        else:
            print(f"\n  Day {day['day_number']}: {day['day_label']}")
            for ex in day["exercises"]:
                print(
                    f"    • {ex['name']}  {ex['target_sets']}×{ex['target_reps']}"
                    f"  rest:{ex['rest_seconds']}s"
                )


def cmd_exercises(args) -> None:
    data = _get("/exercises")
    print(f"\n📚 Exercise Database: {data['count']} exercises\n")
    if args.search:
        term = args.search.lower()
        filtered = [
            e for e in data["exercises"]
            if term in e["name"].lower()
            or any(term in m for m in e["muscles_primary"])
        ]
        print(f"  Showing {len(filtered)} results for '{args.search}'\n")
    else:
        filtered = data["exercises"][:50]

    for e in filtered:
        muscles = ", ".join(e["muscles_primary"])
        equip = ", ".join(e["equipment"])
        print(f"  • {e['name']} [{e['difficulty']}]")
        print(f"    Muscles: {muscles}  |  Equipment: {equip}")


def main():
    parser = argparse.ArgumentParser(
        description="AI Workout Generator CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="cmd")

    gen = sub.add_parser("generate", help="Generate a new workout plan")
    gen.add_argument("--goal", default="hypertrophy",
                     choices=["strength", "hypertrophy", "weight_loss", "endurance", "general_fitness"])
    gen.add_argument("--experience", default="intermediate",
                     choices=["beginner", "intermediate", "advanced"])
    gen.add_argument("--days", type=int, default=3)
    gen.add_argument("--equipment", help="Comma-separated equipment list")
    gen.set_defaults(func=cmd_generate)

    sub.add_parser("list", help="List saved workout plans").set_defaults(func=cmd_list)

    get_p = sub.add_parser("get", help="Get a saved plan by ID")
    get_p.add_argument("plan_id", type=int)
    get_p.set_defaults(func=cmd_get)

    exp = sub.add_parser("exercises", help="Browse the exercise database")
    exp.add_argument("--search", help="Filter by name or muscle")
    exp.set_defaults(func=cmd_exercises)

    args = parser.parse_args()
    if not args.cmd:
        parser.print_help()
        sys.exit(1)
    args.func(args)


if __name__ == "__main__":
    main()
