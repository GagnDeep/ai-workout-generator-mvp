"""
Built-in exercise database — 60+ exercises covering all major movement patterns.
Each exercise is tagged with:
  - muscles_primary: list of primary muscle groups
  - muscles_secondary: list of secondary/stabilizer muscles
  - equipment: what is needed
  - difficulty: beginner / intermediate / advanced
  - category: push / pull / legs / core / cardio
"""

EXERCISES: list[dict] = [
    # ── CHEST ──────────────────────────────────────────────────────────────
    {
        "id": 1,
        "name": "Barbell Bench Press",
        "muscles_primary": ["chest"],
        "muscles_secondary": ["triceps", "front_delts"],
        "equipment": ["barbell", "bench"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Lie flat on bench, feet on floor. Grip barbell slightly wider than "
            "shoulder width. Lower to mid-chest, press up to lockout."
        ),
    },
    {
        "id": 2,
        "name": "Incline Dumbbell Press",
        "muscles_primary": ["upper_chest"],
        "muscles_secondary": ["triceps", "front_delts"],
        "equipment": ["dumbbells", "incline_bench"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Set bench to 30-45°. Press dumbbells from shoulder to lockout, "
            "squeeze chest at top."
        ),
    },
    {
        "id": 3,
        "name": "Dumbbell Flyes",
        "muscles_primary": ["chest"],
        "muscles_secondary": ["front_delts"],
        "equipment": ["dumbbells", "bench"],
        "difficulty": "beginner",
        "category": "push",
        "instructions": (
            "Lie flat, arms wide with slight elbow bend. Lower dumbbells in an arc "
            "until chest stretch, then squeeze back up."
        ),
    },
    {
        "id": 4,
        "name": "Push-Up",
        "muscles_primary": ["chest", "triceps"],
        "muscles_secondary": ["front_delts", "core"],
        "equipment": ["bodyweight"],
        "difficulty": "beginner",
        "category": "push",
        "instructions": (
            "Hands shoulder-width, body straight from head to heels. Lower chest "
            "to floor, press back up."
        ),
    },
    {
        "id": 5,
        "name": "Cable Crossover",
        "muscles_primary": ["chest"],
        "muscles_secondary": ["front_delts", "triceps"],
        "equipment": ["cable_machine"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Set cables high. Lean slightly forward, bring handles together in "
            "front of body. Squeeze chest, return slowly."
        ),
    },
    {
        "id": 6,
        "name": "Decline Bench Press",
        "muscles_primary": ["lower_chest"],
        "muscles_secondary": ["triceps", "front_delts"],
        "equipment": ["barbell", "declined_bench"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Secure feet at top of decline bench. Lower barbell to lower chest "
            "and press up."
        ),
    },
    # ── BACK ───────────────────────────────────────────────────────────────
    {
        "id": 7,
        "name": "Deadlift",
        "muscles_primary": ["back", "glutes", "hamstrings"],
        "muscles_secondary": ["traps", "lats", "core"],
        "equipment": ["barbell"],
        "difficulty": "advanced",
        "category": "pull",
        "instructions": (
            "Stand with feet hip-width over bar. Hinge at hips, grip bar. Drive "
            "through heels, extend hips and knees to stand. Reverse to lower."
        ),
    },
    {
        "id": 8,
        "name": "Barbell Row",
        "muscles_primary": ["lats", "rhomboids"],
        "muscles_secondary": ["biceps", "rear_delts", "traps"],
        "equipment": ["barbell"],
        "difficulty": "intermediate",
        "category": "pull",
        "instructions": (
            "Hinge at hips, back flat. Pull barbell to lower chest, squeeze "
            "shoulder blades. Lower with control."
        ),
    },
    {
        "id": 9,
        "name": "Pull-Up",
        "muscles_primary": ["lats", "biceps"],
        "muscles_secondary": ["rear_delts", "forearms", "core"],
        "equipment": ["pull_up_bar"],
        "difficulty": "intermediate",
        "category": "pull",
        "instructions": (
            "Hang from bar with overhand grip shoulder-width. Pull chest to bar, "
            "lower with control."
        ),
    },
    {
        "id": 10,
        "name": "Lat Pulldown",
        "muscles_primary": ["lats"],
        "muscles_secondary": ["biceps", "rear_delts"],
        "equipment": ["cable_machine"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Grip bar wider than shoulders. Pull to upper chest, lean back "
            "slightly. Extend arms fully at bottom."
        ),
    },
    {
        "id": 11,
        "name": "Seated Cable Row",
        "muscles_primary": ["lats", "rhomboids"],
        "muscles_secondary": ["biceps", "rear_delts"],
        "equipment": ["cable_machine"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Sit upright, feet on platform. Pull handle to lower abdomen, "
            "squeeze shoulder blades, return."
        ),
    },
    {
        "id": 12,
        "name": "Dumbbell Row",
        "muscles_primary": ["lats", "rhomboids"],
        "muscles_secondary": ["biceps", "rear_delts"],
        "equipment": ["dumbbell", "bench"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Place one knee and hand on bench. Row dumbbell to hip, keeping "
            "torso stable."
        ),
    },
    {
        "id": 13,
        "name": "Chin-Up",
        "muscles_primary": ["lats", "biceps"],
        "muscles_secondary": ["rear_delts", "forearms"],
        "equipment": ["pull_up_bar"],
        "difficulty": "intermediate",
        "category": "pull",
        "instructions": (
            "Underhand grip shoulder-width. Pull chin above bar, lower with "
            "control."
        ),
    },
    {
        "id": 14,
        "name": "T-Bar Row",
        "muscles_primary": ["lats", "rhomboids"],
        "muscles_secondary": ["biceps", "traps"],
        "equipment": ["landmine", "barbell"],
        "difficulty": "intermediate",
        "category": "pull",
        "instructions": (
            "Straddle T-bar, chest against pad. Pull weight to chest, squeeze "
            "between shoulder blades."
        ),
    },
    {
        "id": 15,
        "name": "Face Pull",
        "muscles_primary": ["rear_delts", "traps"],
        "muscles_secondary": ["rhomboids", "rotator_cuff"],
        "equipment": ["cable_machine"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Rope attachment at face height. Pull to either side of face with "
            "external rotation. Squeeze rear delts."
        ),
    },
    # ── SHOULDERS ──────────────────────────────────────────────────────────
    {
        "id": 16,
        "name": "Overhead Press",
        "muscles_primary": ["front_delts", "side_delts"],
        "muscles_secondary": ["triceps", "upper_chest"],
        "equipment": ["barbell"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Barbell at shoulders, feet shoulder-width. Press overhead to lockout, "
            "lower with control."
        ),
    },
    {
        "id": 17,
        "name": "Dumbbell Shoulder Press",
        "muscles_primary": ["front_delts", "side_delts"],
        "muscles_secondary": ["triceps"],
        "equipment": ["dumbbells"],
        "difficulty": "beginner",
        "category": "push",
        "instructions": (
            "Seated or standing, dumbbells at ears. Press to lockout overhead, "
            "lower slowly."
        ),
    },
    {
        "id": 18,
        "name": "Lateral Raise",
        "muscles_primary": ["side_delts"],
        "muscles_secondary": ["front_delts", "traps"],
        "equipment": ["dumbbells"],
        "difficulty": "beginner",
        "category": "push",
        "instructions": (
            "Stand with dumbbells at sides. Raise arms to shoulder height with "
            "slight forward lean. Lower slowly."
        ),
    },
    {
        "id": 19,
        "name": "Front Raise",
        "muscles_primary": ["front_delts"],
        "muscles_secondary": ["side_delts"],
        "equipment": ["dumbbells"],
        "difficulty": "beginner",
        "category": "push",
        "instructions": (
            "Stand, dumbbells at thighs. Raise one or both arms to shoulder "
            "height in front of body."
        ),
    },
    {
        "id": 20,
        "name": "Arnold Press",
        "muscles_primary": ["front_delts", "side_delts"],
        "muscles_secondary": ["triceps"],
        "equipment": ["dumbbells"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Start palms facing you at shoulder height. Rotate palms out as you "
            "press overhead, reverse on the way down."
        ),
    },
    {
        "id": 21,
        "name": "Reverse Pec Deck",
        "muscles_primary": ["rear_delts"],
        "muscles_secondary": ["rhomboids", "traps"],
        "equipment": ["pec_deck_machine"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Sit facing pad. Push handles back in wide arc, squeezing rear "
            "delts. Return slowly."
        ),
    },
    # ── ARMS: BICEPS ──────────────────────────────────────────────────────
    {
        "id": 22,
        "name": "Barbell Curl",
        "muscles_primary": ["biceps"],
        "muscles_secondary": ["forearms"],
        "equipment": ["barbell"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Stand with barbell at thighs, arms extended. Curl to shoulders "
            "without swinging. Lower with control."
        ),
    },
    {
        "id": 23,
        "name": "Dumbbell Hammer Curl",
        "muscles_primary": ["biceps", "brachialis"],
        "muscles_secondary": ["forearms"],
        "equipment": ["dumbbells"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Neutral grip (palms facing each other). Curl to shoulders keeping "
            "elbows pinned."
        ),
    },
    {
        "id": 24,
        "name": "Preacher Curl",
        "muscles_primary": ["biceps"],
        "muscles_secondary": ["forearms"],
        "equipment": ["ez_bar", "preacher_bench"],
        "difficulty": "intermediate",
        "category": "pull",
        "instructions": (
            "Rest arms on preacher bench. Curl weight up, squeeze at top, "
            "lower until arms fully extended."
        ),
    },
    {
        "id": 25,
        "name": "Concentration Curl",
        "muscles_primary": ["biceps"],
        "muscles_secondary": ["forearms"],
        "equipment": ["dumbbell"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Seated, elbow braced against inner thigh. Curl dumbbell to "
            "shoulder, squeeze, lower slowly."
        ),
    },
    {
        "id": 26,
        "name": "Cable Curl",
        "muscles_primary": ["biceps"],
        "muscles_secondary": ["forearms"],
        "equipment": ["cable_machine"],
        "difficulty": "beginner",
        "category": "pull",
        "instructions": (
            "Low pulley with bar. Curl to shoulders keeping elbows stationary. "
            "Control the negative."
        ),
    },
    # ── ARMS: TRICEPS ─────────────────────────────────────────────────────
    {
        "id": 27,
        "name": "Tricep Dip",
        "muscles_primary": ["triceps"],
        "muscles_secondary": ["chest", "front_delts"],
        "equipment": ["dip_bars"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Support yourself on bars, lower until upper arms parallel to floor. "
            "Press back up to lockout."
        ),
    },
    {
        "id": 28,
        "name": "Tricep Pushdown",
        "muscles_primary": ["triceps"],
        "muscles_secondary": [],
        "equipment": ["cable_machine"],
        "difficulty": "beginner",
        "category": "push",
        "instructions": (
            "High pulley with rope or bar. Push down until arms straight, "
            "leaning slightly. Return with control."
        ),
    },
    {
        "id": 29,
        "name": "Skull Crusher",
        "muscles_primary": ["triceps"],
        "muscles_secondary": [],
        "equipment": ["ez_bar", "bench"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Lie flat, arms extended holding bar above chest. Lower bar to "
            "forehead by bending elbows only. Extend back up."
        ),
    },
    {
        "id": 30,
        "name": "Overhead Tricep Extension",
        "muscles_primary": ["triceps"],
        "muscles_secondary": [],
        "equipment": ["dumbbell"],
        "difficulty": "beginner",
        "category": "push",
        "instructions": (
            "Stand or seated, dumbbell held overhead with both hands. Lower "
            "behind head by bending elbows. Extend to lockout."
        ),
    },
    {
        "id": 31,
        "name": "Close-Grip Bench Press",
        "muscles_primary": ["triceps", "chest"],
        "muscles_secondary": ["front_delts"],
        "equipment": ["barbell", "bench"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Grip barbell at shoulder width or narrower. Lower to lower chest "
            "and press. Keep elbows tucked."
        ),
    },
    # ── LEGS: QUADS ────────────────────────────────────────────────────────
    {
        "id": 32,
        "name": "Barbell Back Squat",
        "muscles_primary": ["quads", "glutes"],
        "muscles_secondary": ["hamstrings", "core", "calves"],
        "equipment": ["barbell", "squat_rack"],
        "difficulty": "advanced",
        "category": "legs",
        "instructions": (
            "Bar on upper back. Feet shoulder-width. Descend until thighs "
            "parallel or below, drive through heels to stand."
        ),
    },
    {
        "id": 33,
        "name": "Front Squat",
        "muscles_primary": ["quads", "core"],
        "muscles_secondary": ["glutes", "upper_back"],
        "equipment": ["barbell", "squat_rack"],
        "difficulty": "advanced",
        "category": "legs",
        "instructions": (
            "Bar racked on front delts with elbows high. Descend keeping "
            "torso upright. Drive through heels."
        ),
    },
    {
        "id": 34,
        "name": "Leg Press",
        "muscles_primary": ["quads", "glutes"],
        "muscles_secondary": ["hamstrings"],
        "equipment": ["leg_press_machine"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Feet shoulder-width on platform. Lower weight by bending knees "
            "to 90°, press back without locking knees."
        ),
    },
    {
        "id": 35,
        "name": "Leg Extension",
        "muscles_primary": ["quads"],
        "muscles_secondary": [],
        "equipment": ["leg_extension_machine"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Sit with back against pad, ankles behind roller. Extend legs to "
            "straight, squeeze quads, lower slowly."
        ),
    },
    {
        "id": 36,
        "name": "Walking Lunge",
        "muscles_primary": ["quads", "glutes"],
        "muscles_secondary": ["hamstrings", "core"],
        "equipment": ["dumbbells"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Hold dumbbells, step forward into lunge until both knees at 90°. "
            "Drive front heel to step forward, alternate legs."
        ),
    },
    {
        "id": 37,
        "name": "Bulgarian Split Squat",
        "muscles_primary": ["quads", "glutes"],
        "muscles_secondary": ["hamstrings", "core"],
        "equipment": ["dumbbells", "bench"],
        "difficulty": "intermediate",
        "category": "legs",
        "instructions": (
            "Rear foot elevated on bench. Lower front leg until thigh "
            "parallel to floor. Drive through front heel."
        ),
    },
    {
        "id": 38,
        "name": "Goblet Squat",
        "muscles_primary": ["quads", "glutes"],
        "muscles_secondary": ["core", "upper_back"],
        "equipment": ["dumbbell", "kettlebell"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Hold weight at chest. Feet wider than shoulders, toes out. "
            "Squat deep, drive through heels to stand."
        ),
    },
    {
        "id": 39,
        "name": "Hack Squat",
        "muscles_primary": ["quads", "glutes"],
        "muscles_secondary": ["hamstrings"],
        "equipment": ["hack_squat_machine"],
        "difficulty": "intermediate",
        "category": "legs",
        "instructions": (
            "Position shoulders under pads, back against pad. Descend until "
            "knees at 90°, press back up."
        ),
    },
    # ── LEGS: HAMSTRINGS / GLUTES ─────────────────────────────────────────
    {
        "id": 40,
        "name": "Romanian Deadlift",
        "muscles_primary": ["hamstrings", "glutes"],
        "muscles_secondary": ["lower_back", "traps"],
        "equipment": ["barbell"],
        "difficulty": "intermediate",
        "category": "pull",
        "instructions": (
            "Hold barbell at hips, slight knee bend. Hinge at hips, lower "
            "bar along shins until hamstring stretch. Drive hips forward."
        ),
    },
    {
        "id": 41,
        "name": "Lying Leg Curl",
        "muscles_primary": ["hamstrings"],
        "muscles_secondary": [],
        "equipment": ["leg_curl_machine"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Lie face down, ankles under roller. Curl heels to glutes, squeeze "
            "hamstrings, lower slowly."
        ),
    },
    {
        "id": 42,
        "name": "Seated Leg Curl",
        "muscles_primary": ["hamstrings"],
        "muscles_secondary": [],
        "equipment": ["leg_curl_machine"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Sit upright, ankles under roller. Curl heels to glutes, squeeze "
            "hamstrings at top."
        ),
    },
    {
        "id": 43,
        "name": "Hip Thrust",
        "muscles_primary": ["glutes"],
        "muscles_secondary": ["hamstrings"],
        "equipment": ["barbell", "bench"],
        "difficulty": "intermediate",
        "category": "legs",
        "instructions": (
            "Upper back on bench, barbell over hips. Drive hips up squeezing "
            "glutes at top. Lower under control."
        ),
    },
    {
        "id": 44,
        "name": "Glute Bridge",
        "muscles_primary": ["glutes"],
        "muscles_secondary": ["hamstrings"],
        "equipment": ["bodyweight"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Lie face up, knees bent, feet flat. Drive hips to ceiling "
            "squeezing glutes. Lower with control."
        ),
    },
    {
        "id": 45,
        "name": "Nordic Hamstring Curl",
        "muscles_primary": ["hamstrings"],
        "muscles_secondary": [],
        "equipment": ["bodyweight"],
        "difficulty": "advanced",
        "category": "legs",
        "instructions": (
            "Kneel with ankles secured. Lower torso forward keeping hips "
            "extended. Use hamstrings to control descent, push back up."
        ),
    },
    {
        "id": 46,
        "name": "Good Morning",
        "muscles_primary": ["hamstrings", "glutes", "lower_back"],
        "muscles_secondary": ["traps"],
        "equipment": ["barbell"],
        "difficulty": "advanced",
        "category": "pull",
        "instructions": (
            "Bar on upper back, feet hip-width. Hinge at hips keeping back "
            "flat until torso near parallel to floor. Stand back up."
        ),
    },
    # ── CALVES ────────────────────────────────────────────────────────────
    {
        "id": 47,
        "name": "Standing Calf Raise",
        "muscles_primary": ["calves"],
        "muscles_secondary": [],
        "equipment": ["calf_raise_machine"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Shoulders under pads, rise onto toes fully, squeeze calves. "
            "Lower heels below platform for full stretch."
        ),
    },
    {
        "id": 48,
        "name": "Seated Calf Raise",
        "muscles_primary": ["calves"],
        "muscles_secondary": [],
        "equipment": ["seated_calf_machine"],
        "difficulty": "beginner",
        "category": "legs",
        "instructions": (
            "Knees under roller. Rise onto toes, squeeze, lower until "
            "calves fully stretched."
        ),
    },
    # ── CORE ──────────────────────────────────────────────────────────────
    {
        "id": 49,
        "name": "Plank",
        "muscles_primary": ["core", "transverse_abdominis"],
        "muscles_secondary": ["shoulders", "glutes"],
        "equipment": ["bodyweight"],
        "difficulty": "beginner",
        "category": "core",
        "instructions": (
            "Forearms and toes on ground, body straight. Brace abs, hold "
            "position without sagging or piking."
        ),
    },
    {
        "id": 50,
        "name": "Hanging Leg Raise",
        "muscles_primary": ["core", "hip_flexors"],
        "muscles_secondary": ["forearms"],
        "equipment": ["pull_up_bar"],
        "difficulty": "intermediate",
        "category": "core",
        "instructions": (
            "Hang from bar, legs straight. Raise legs to 90° or higher by "
            "tilting pelvis. Lower slowly."
        ),
    },
    {
        "id": 51,
        "name": "Cable Crunch",
        "muscles_primary": ["core"],
        "muscles_secondary": [],
        "equipment": ["cable_machine"],
        "difficulty": "beginner",
        "category": "core",
        "instructions": (
            "Kneel at high pulley with rope. Crunch down bringing elbows "
            "toward knees. Resist the weight on the way up."
        ),
    },
    {
        "id": 52,
        "name": "Ab Wheel Rollout",
        "muscles_primary": ["core"],
        "muscles_secondary": ["lats", "shoulders"],
        "equipment": ["ab_wheel"],
        "difficulty": "intermediate",
        "category": "core",
        "instructions": (
            "Kneel holding ab wheel. Roll forward keeping core tight, "
            "extend back to start."
        ),
    },
    {
        "id": 53,
        "name": "Russian Twist",
        "muscles_primary": ["obliques"],
        "muscles_secondary": ["core"],
        "equipment": ["bodyweight", "plate"],
        "difficulty": "beginner",
        "category": "core",
        "instructions": (
            "Sit with knees bent, lean back slightly. Rotate torso side to "
            "side, optionally holding a weight plate."
        ),
    },
    {
        "id": 54,
        "name": "Dead Bug",
        "muscles_primary": ["core"],
        "muscles_secondary": ["hip_flexors"],
        "equipment": ["bodyweight"],
        "difficulty": "beginner",
        "category": "core",
        "instructions": (
            "Lie face up, arms up and knees at 90°. Lower opposite arm and "
            "leg, return. Keep lower back pressed to floor."
        ),
    },
    {
        "id": 55,
        "name": "Pallof Press",
        "muscles_primary": ["core", "obliques"],
        "muscles_secondary": [],
        "equipment": ["cable_machine"],
        "difficulty": "intermediate",
        "category": "core",
        "instructions": (
            "Stand perpendicular to cable machine. Press handle straight out "
            "from chest, resisting rotation. Return."
        ),
    },
    # ── COMPOUND / FULL BODY ──────────────────────────────────────────────
    {
        "id": 56,
        "name": "Burpee",
        "muscles_primary": ["full_body"],
        "muscles_secondary": ["chest", "quads", "core"],
        "equipment": ["bodyweight"],
        "difficulty": "intermediate",
        "category": "cardio",
        "instructions": (
            "Stand, drop to push-up, perform push-up, jump feet to hands, "
            "leap overhead with arms. That is one rep."
        ),
    },
    {
        "id": 57,
        "name": "Clean and Press",
        "muscles_primary": ["full_body", "shoulders"],
        "muscles_secondary": ["back", "glutes", "quads"],
        "equipment": ["barbell"],
        "difficulty": "advanced",
        "category": "push",
        "instructions": (
            "Explosively pull bar from floor to shoulders (clean), then "
            "press overhead. Lower and repeat."
        ),
    },
    {
        "id": 58,
        "name": "Kettlebell Swing",
        "muscles_primary": ["glutes", "hamstrings", "core"],
        "muscles_secondary": ["shoulders", "back"],
        "equipment": ["kettlebell"],
        "difficulty": "intermediate",
        "category": "pull",
        "instructions": (
            "Hinge at hips, swing kettlebell between legs. Drive hips "
            "forward explosively, swing to chest height. Control the descent."
        ),
    },
    {
        "id": 59,
        "name": "Box Jump",
        "muscles_primary": ["quads", "glutes", "calves"],
        "muscles_secondary": ["core"],
        "equipment": ["box"],
        "difficulty": "beginner",
        "category": "cardio",
        "instructions": (
            "Stand facing box. Swing arms, jump and land softly on box "
            "with both feet. Step down."
        ),
    },
    {
        "id": 60,
        "name": "Dumbbell Thruster",
        "muscles_primary": ["quads", "shoulders"],
        "muscles_secondary": ["glutes", "core", "triceps"],
        "equipment": ["dumbbells"],
        "difficulty": "intermediate",
        "category": "push",
        "instructions": (
            "Start in front squat position with dumbbells at shoulders. "
            "Squat, then press dumbbells overhead as you stand."
        ),
    },
    {
        "id": 61,
        "name": "Mountain Climber",
        "muscles_primary": ["core", "hip_flexors"],
        "muscles_secondary": ["chest", "shoulders"],
        "equipment": ["bodyweight"],
        "difficulty": "beginner",
        "category": "cardio",
        "instructions": (
            "Push-up position. Drive one knee to chest, quickly switch. "
            "Keep hips level and core braced."
        ),
    },
    {
        "id": 62,
        "name": "Battle Ropes",
        "muscles_primary": ["shoulders", "core"],
        "muscles_secondary": ["back", "biceps"],
        "equipment": ["battle_ropes"],
        "difficulty": "beginner",
        "category": "cardio",
        "instructions": (
            "Anchor ropes at waist height. Create alternating waves by "
            "snapping ropes up and down with explosive arm cycles."
        ),
    },
    {
        "id": 63,
        "name": "Rowing Machine",
        "muscles_primary": ["back", "glutes"],
        "muscles_secondary": ["biceps", "quads", "core"],
        "equipment": ["rowing_machine"],
        "difficulty": "beginner",
        "category": "cardio",
        "instructions": (
            "Push with legs, lean back, pull handle to lower chest. Return: "
            "arms, lean forward, bend knees. Maintain steady rhythm."
        ),
    },
    {
        "id": 64,
        "name": "Pull-Up with Knee Raise",
        "muscles_primary": ["lats", "core"],
        "muscles_secondary": ["biceps", "hip_flexors"],
        "equipment": ["pull_up_bar"],
        "difficulty": "intermediate",
        "category": "pull",
        "instructions": (
            "Perform a pull-up. At the top, raise knees to 90°. Lower "
            "legs and arms in controlled fashion."
        ),
    },
    {
        "id": 65,
        "name": "Dumbbell Snatch",
        "muscles_primary": ["shoulders", "glutes", "core"],
        "muscles_secondary": ["back", "quads"],
        "equipment": ["dumbbell"],
        "difficulty": "advanced",
        "category": "push",
        "instructions": (
            "Start with dumbbell between legs. Explosively pull dumbbell "
            "up overhead in one motion. Lower under control."
        ),
    },
]

# Equipment key → display name
EQUIPMENT_NAMES = {
    "barbell": "Barbell",
    "dumbbells": "Dumbbells",
    "dumbbell": "Dumbbell",
    "cable_machine": "Cable Machine",
    "pull_up_bar": "Pull-up Bar",
    "bench": "Flat Bench",
    "incline_bench": "Incline Bench",
    "declined_bench": "Decline Bench",
    "squat_rack": "Squat Rack",
    "leg_press_machine": "Leg Press Machine",
    "leg_curl_machine": "Leg Curl Machine",
    "calf_raise_machine": "Calf Raise Machine",
    "seated_calf_machine": "Seated Calf Raise Machine",
    "pec_deck_machine": "Pec Deck Machine",
    "hack_squat_machine": "Hack Squat Machine",
    "preacher_bench": "Preacher Bench",
    "dip_bars": "Dip Bars",
    "landmine": "Landmine",
    "ez_bar": "EZ Bar",
    "kettlebell": "Kettlebell",
    "dumbbell": "Dumbbell",
    "ab_wheel": "Ab Wheel",
    "battle_ropes": "Battle Ropes",
    "rowing_machine": "Rowing Machine",
    "box": "Box/Step",
    "bodyweight": "Bodyweight Only",
    "plate": "Weight Plate",
}

# Muscle group → display name
MUSCLE_NAMES = {
    "chest": "Chest",
    "upper_chest": "Upper Chest",
    "lower_chest": "Lower Chest",
    "lats": "Latissimus Dorsi",
    "rhomboids": "Rhomboids",
    "traps": "Trapezius",
    "rear_delts": "Rear Deltoids",
    "front_delts": "Front Deltoids",
    "side_delts": "Side Deltoids",
    "shoulders": "Shoulders",
    "biceps": "Biceps",
    "brachialis": "Brachialis",
    "forearms": "Forearms",
    "triceps": "Triceps",
    "quads": "Quadriceps",
    "hamstrings": "Hamstrings",
    "glutes": "Glutes",
    "calves": "Calves",
    "lower_back": "Lower Back",
    "core": "Core",
    "obliques": "Obliques",
    "transverse_abdominis": "Transverse Abdominis",
    "hip_flexors": "Hip Flexors",
    "rotator_cuff": "Rotator Cuff",
    "upper_back": "Upper Back",
    "full_body": "Full Body",
}


def get_exercise_by_id(eid: int) -> dict | None:
    for e in EXERCISES:
        if e["id"] == eid:
            return e
    return None


def filter_exercises(
    equipment: list[str] | None = None,
    muscles: list[str] | None = None,
    max_difficulty: str | None = None,
    category: str | None = None,
) -> list[dict]:
    """
    Return exercises matching all given filters.
    If a filter is None it is ignored.
    """
    result = EXERCISES
    if equipment:
        result = [e for e in result if any(eq in e["equipment"] for eq in equipment)]
    if muscles:
        result = [
            e
            for e in result
            if any(m in e["muscles_primary"] + e["muscles_secondary"] for m in muscles)
        ]
    if max_difficulty:
        order = ["beginner", "intermediate", "advanced"]
        max_idx = order.index(max_difficulty)
        result = [e for e in result if order.index(e["difficulty"]) <= max_idx]
    if category:
        result = [e for e in result if e["category"] == category]
    return result
