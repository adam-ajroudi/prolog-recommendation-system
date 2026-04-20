"""
CS152 LBA – Hyderabad Restaurant Expert System
Web GUI Frontend  (Extension 3: graphical user interface)

Requirements:
    pip install flask pyswip

Usage:
    python restaurant_gui.py
    Open http://localhost:5000 in your browser

Architecture:
    Browser (HTML/CSS/JS)  →  Flask API  →  PySWIP  →  restaurant_expert.pl
    All inference stays in Prolog.  Flask is a thin web adapter.
"""

import sys
import os
from flask import Flask, render_template, request, jsonify

try:
    from pyswip import Prolog
except ImportError:
    print("pyswip not found. Run:  pip install pyswip")
    sys.exit(1)

# ---------------------------------------------------------------------------
# Flask app
# ---------------------------------------------------------------------------

app = Flask(__name__)

# ---------------------------------------------------------------------------
# PySWIP setup
# ---------------------------------------------------------------------------

prolog = Prolog()
pl_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "restaurant_expert.pl")
if not os.path.exists(pl_file):
    print(f"Cannot find restaurant_expert.pl at: {pl_file}")
    sys.exit(1)
prolog.consult(pl_file)

# ---------------------------------------------------------------------------
# Askable definitions  (mirrors restaurant_expert.pl Section 3)
# Extension 2: natural-language prompts instead of "attribute is value"
# ---------------------------------------------------------------------------

ASKABLES = [
    {
        "attr": "cuisine",
        "prompt": "What kind of food are you craving?",
        "subtitle": "Pick the cuisine that sounds good right now.",
        "options": ["hyderabadi", "south_indian", "north_indian",
                     "cafe_continental", "indo_chinese", "street_food"],
        "labels": {
            "hyderabadi": "Hyderabadi",
            "south_indian": "South Indian",
            "north_indian": "North Indian",
            "cafe_continental": "Café / Continental",
            "indo_chinese": "Indo-Chinese",
            "street_food": "Street Food",
        },
        "icons": {
            "hyderabadi": "🍗", "south_indian": "🥘", "north_indian": "🫓",
            "cafe_continental": "☕", "indo_chinese": "🥡", "street_food": "🛒",
        },
    },
    {
        "attr": "budget",
        "prompt": "What's your budget per person?",
        "subtitle": "In Indian Rupees — Zomato's 'cost for two' halved.",
        "options": ["under_200", "200_to_500", "500_to_1000", "above_1000"],
        "labels": {
            "under_200": "Under ₹200",
            "200_to_500": "₹200 – ₹500",
            "500_to_1000": "₹500 – ₹1,000",
            "above_1000": "Above ₹1,000",
        },
        "icons": {
            "under_200": "💰", "200_to_500": "💰💰",
            "500_to_1000": "💰💰💰", "above_1000": "💎",
        },
    },
    {
        "attr": "dietary_pref",
        "prompt": "What's your dietary preference?",
        "subtitle": "This filters out incompatible restaurants immediately.",
        "options": ["veg", "non_veg", "egg_ok"],
        "labels": {
            "veg": "Vegetarian", "non_veg": "Non-Vegetarian",
            "egg_ok": "Eggitarian",
        },
        "icons": {"veg": "🥬", "non_veg": "🍖", "egg_ok": "🥚"},
    },
    {
        "attr": "meal",
        "prompt": "Which meal are you looking for?",
        "subtitle": "Many Hyderabadi restaurants close between 3 and 6 PM.",
        "options": ["breakfast", "lunch", "dinner", "late_night"],
        "labels": {"late_night": "Late Night"},
        "icons": {"breakfast": "🌅", "lunch": "☀️",
                   "dinner": "🌙", "late_night": "🌃"},
    },
    {
        "attr": "distance",
        "prompt": "How far are you willing to travel?",
        "subtitle": "From At Home Apartments, Kondapur.",
        "options": ["walking", "short_ride", "any"],
        "labels": {
            "walking": "Walking (< 1.5 km)",
            "short_ride": "Short Ride (< 5 km)",
            "any": "Anywhere",
        },
        "icons": {"walking": "🚶", "short_ride": "🛺", "any": "🗺️"},
    },
    {
        "attr": "ambiance",
        "prompt": "What vibe are you going for?",
        "subtitle": "Pick the atmosphere you're in the mood for.",
        "options": ["street_casual", "cafe", "family_restaurant", "fine_dining"],
        "labels": {
            "street_casual": "Street / Casual",
            "cafe": "Café",
            "family_restaurant": "Family Restaurant",
            "fine_dining": "Fine Dining",
        },
        "icons": {
            "street_casual": "🏪", "cafe": "☕",
            "family_restaurant": "🍽️", "fine_dining": "🥂",
        },
    },
    {
        "attr": "spice_level",
        "prompt": "How much heat can you handle?",
        "subtitle": "Hyderabad food can be intense — be honest.",
        "options": ["mild", "medium", "spicy"],
        "labels": {},
        "icons": {"mild": "🫑", "medium": "🌶️", "spicy": "🔥"},
    },
    {
        "attr": "group_size",
        "prompt": "How many people are eating?",
        "subtitle": "Affects seating and reservation suitability.",
        "options": ["solo", "small_group", "large_group"],
        "labels": {
            "solo": "Just Me",
            "small_group": "Small Group (2–5)",
            "large_group": "Large Group (6+)",
        },
        "icons": {"solo": "🧍", "small_group": "👥", "large_group": "👨‍👩‍👦‍👦"},
    },
    {
        "attr": "time_available",
        "prompt": "How much time do you have?",
        "subtitle": "Quick bite filters out fine dining and slow-service spots.",
        "options": ["quick_bite", "relaxed"],
        "labels": {
            "quick_bite": "Quick Bite (< 30 min)",
            "relaxed": "Relaxed Sit-Down",
        },
        "icons": {"quick_bite": "⚡", "relaxed": "🕰️"},
    },
]

QUOTED_ATOMS = {"200_to_500", "500_to_1000"}

# Distance lattice — mirrors distance_ok/2 in Prolog
DISTANCE_OK = {
    ("walking", "walking"), ("walking", "short_ride"), ("walking", "any"),
    ("short_ride", "short_ride"), ("short_ride", "any"),
    ("any", "any"),
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def pl_atom(value: str) -> str:
    if value in QUOTED_ATOMS:
        return f"'{value}'"
    return value


def get_option_label(askable: dict, value: str) -> str:
    return askable.get("labels", {}).get(value, value.replace("_", " ").title())


def fetch_all_restaurants() -> list[dict]:
    """Pull every restaurant/10 fact from Prolog into Python dicts."""
    rows = list(prolog.query(
        "restaurant(Id, Cuisine, Budget, Diet, Meals, Dist, Amb, Spice, Grp, Time)"
    ))
    out = []
    for r in rows:
        meals = r["Meals"]
        if not isinstance(meals, list):
            meals = [meals]
        out.append({
            "id":             str(r["Id"]),
            "cuisine":        str(r["Cuisine"]),
            "budget":         str(r["Budget"]),
            "dietary_pref":   str(r["Diet"]),
            "meals":          [str(m) for m in meals],
            "distance":       str(r["Dist"]),
            "ambiance":       str(r["Amb"]),
            "spice_level":    str(r["Spice"]),
            "group_size":     str(r["Grp"]),
            "time_available": str(r["Time"]),
        })
    return out


def restaurants_matching(restaurants: list[dict], answers: dict) -> list[dict]:
    """Return restaurants consistent with all answers given so far."""
    filtered = []
    for r in restaurants:
        ok = True
        for attr, val in answers.items():
            if attr == "meal":
                if val not in r["meals"]:
                    ok = False
            elif attr == "distance":
                if (r["distance"], val) not in DISTANCE_OK:
                    ok = False
            else:
                if r.get(attr) != val:
                    ok = False
            if not ok:
                break
        if ok:
            filtered.append(r)
    return filtered


def viable_options(remaining: list[dict], attr: str, all_opts: list[str]) -> list[str]:
    """Which option values for `attr` are still reachable given remaining restaurants?"""
    if attr == "meal":
        reachable = set()
        for r in remaining:
            reachable.update(r["meals"])
    elif attr == "distance":
        # User picks willingness; show only those that would yield ≥1 restaurant
        reachable = set()
        for opt in all_opts:
            if any((r["distance"], opt) in DISTANCE_OK for r in remaining):
                reachable.add(opt)
    else:
        reachable = {r[attr] for r in remaining}
    return [o for o in all_opts if o in reachable]


def get_display_name(rid: str) -> str:
    results = list(prolog.query(f"name({rid}, Name)"))
    if results:
        return str(results[0]["Name"])
    return rid

# ---------------------------------------------------------------------------
# Session state  (single-user dev server is fine for a class demo)
# ---------------------------------------------------------------------------

_state: dict = {"answers": {}, "step": 0}

# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/start", methods=["POST"])
def api_start():
    """Reset Prolog and return the first question."""
    list(prolog.query("retractall(known(_, _))"))
    _state["answers"] = {}
    _state["step"] = 0

    all_r = fetch_all_restaurants()
    askable = ASKABLES[0]
    viable = viable_options(all_r, askable["attr"], askable["options"])

    return jsonify(_build_question_response(askable, viable, 0, len(all_r)))


@app.route("/api/answer", methods=["POST"])
def api_answer():
    """Assert one answer, return the next question or results."""
    data = request.json
    attr = data["attr"]
    value = data["value"]

    # Assert into Prolog
    list(prolog.query(f"assertz(known({attr}, {pl_atom(value)}))"))
    _state["answers"][attr] = value
    _state["step"] += 1

    all_r = fetch_all_restaurants()
    remaining = restaurants_matching(all_r, _state["answers"])

    if _state["step"] >= len(ASKABLES):
        return jsonify(_build_results_response())

    askable = ASKABLES[_state["step"]]
    viable = viable_options(remaining, askable["attr"], askable["options"])
    return jsonify(_build_question_response(
        askable, viable, _state["step"], len(remaining),
    ))


@app.route("/api/test/<int:n>", methods=["POST"])
def api_test(n: int):
    """Run a scripted test case and return results."""
    cases = {
        1: [("cuisine","south_indian"),("budget","under_200"),("dietary_pref","veg"),
            ("meal","breakfast"),("distance","short_ride"),("ambiance","street_casual"),
            ("spice_level","medium"),("group_size","small_group"),("time_available","quick_bite")],
        2: [("cuisine","hyderabadi"),("budget","above_1000"),("dietary_pref","non_veg"),
            ("meal","dinner"),("distance","any"),("ambiance","fine_dining"),
            ("spice_level","medium"),("group_size","small_group"),("time_available","relaxed")],
        3: [("cuisine","north_indian"),("budget","200_to_500"),("dietary_pref","veg"),
            ("meal","dinner"),("distance","walking"),("ambiance","family_restaurant"),
            ("spice_level","mild"),("group_size","small_group"),("time_available","quick_bite")],
    }
    if n not in cases:
        return jsonify({"error": f"No test case {n}."}), 400

    list(prolog.query("retractall(known(_, _))"))
    _state["answers"] = {}
    _state["step"] = 9

    for attr, val in cases[n]:
        list(prolog.query(f"assertz(known({attr}, {pl_atom(val)}))"))
        _state["answers"][attr] = val

    result = _build_results_response()
    result["test_case"] = n
    return jsonify(result)

# ---------------------------------------------------------------------------
# Response builders
# ---------------------------------------------------------------------------

def _build_question_response(askable, viable, step, remaining_count):
    return {
        "type": "question",
        "step": step,
        "total": len(ASKABLES),
        "attr": askable["attr"],
        "prompt": askable["prompt"],
        "subtitle": askable.get("subtitle", ""),
        "options": [
            {
                "value": opt,
                "label": get_option_label(askable, opt),
                "icon": askable.get("icons", {}).get(opt, ""),
                "viable": opt in viable,
            }
            for opt in askable["options"]
        ],
        "remaining": remaining_count,
        "answers": _pretty_answers(),
    }


def _build_results_response():
    # 1. Try exact match via Prolog
    direct = list(prolog.query("match(Id, [])"))
    if direct:
        restaurants = [
            {"id": str(r["Id"]), "name": get_display_name(str(r["Id"]))}
            for r in direct
        ]
        return {
            "type": "results",
            "match": "exact",
            "count": len(restaurants),
            "restaurants": restaurants,
            "relaxed": [],
            "answers": _pretty_answers(),
        }

    # 2. Relaxed match via Prolog
    relaxed = list(prolog.query("relax_and_match(Ids, Relaxed)"))
    if relaxed:
        ids = relaxed[0]["Ids"]
        rels = relaxed[0]["Relaxed"]
        if not isinstance(ids, list):
            ids = [ids]
        if not isinstance(rels, list):
            rels = [rels]
        restaurants = [
            {"id": str(rid), "name": get_display_name(str(rid))}
            for rid in ids
        ]
        return {
            "type": "results",
            "match": "relaxed",
            "count": len(restaurants),
            "restaurants": restaurants,
            "relaxed": [str(r).replace("_", " ") for r in rels],
            "answers": _pretty_answers(),
        }

    # 3. No match at all
    return {
        "type": "results",
        "match": "none",
        "count": 0,
        "restaurants": [],
        "relaxed": [],
        "answers": _pretty_answers(),
    }


def _pretty_answers():
    return {k: v.replace("_", " ").title() for k, v in _state["answers"].items()}


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 60)
    print("  Hyderabad Restaurant Expert System — Web GUI")
    print("  Open  http://localhost:5000  in your browser")
    print("=" * 60)
    app.run(debug=False, port=5000)
