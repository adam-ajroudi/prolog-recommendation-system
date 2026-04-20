"""
CS152 LBA - Hyderabad Restaurant Expert System
Python/PySWIP Frontend  (Extension 1: numbered menu-based interaction)

Requirements:
    pip install pyswip

Usage:
    python restaurant_frontend.py           # interactive session
    python restaurant_frontend.py --test 1  # scripted test case (1, 2, or 3)

The Prolog file (restaurant_expert.pl) must be in the same directory.
All recommendation logic lives in Prolog; this file is purely the UI layer.
"""

import sys
import os

try:
    from pyswip import Prolog
except ImportError:
    print("pyswip not found. Run:  pip install pyswip")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Askable definitions  (mirrors Section 3 of restaurant_expert.pl)
# Order matters -- it determines question sequence.
# ---------------------------------------------------------------------------

ASKABLES = [
    ("cuisine",       "What cuisine are you in the mood for?",
     ["hyderabadi", "south_indian", "north_indian",
      "cafe_continental", "indo_chinese", "street_food"]),

    ("budget",        "What is your budget per person (INR)?",
     ["under_200", "200_to_500", "500_to_1000", "above_1000"]),

    ("dietary_pref",  "What is your dietary preference?",
     ["veg", "non_veg", "egg_ok"]),

    ("meal",          "Which meal are you looking for?",
     ["breakfast", "lunch", "dinner", "late_night"]),

    ("distance",      "How far are you willing to travel from Kondapur?",
     ["walking", "short_ride", "any"]),

    ("ambiance",      "What kind of ambiance do you prefer?",
     ["street_casual", "cafe", "family_restaurant", "fine_dining"]),

    ("spice_level",   "How much spice can you handle?",
     ["mild", "medium", "spicy"]),

    ("group_size",    "How many people are eating?",
     ["solo", "small_group", "large_group"]),

    ("time_available","How much time do you have?",
     ["quick_bite", "relaxed"]),
]

# Atoms that must be quoted when passed to Prolog (contain digits or hyphens).
QUOTED_ATOMS = {"200_to_500", "500_to_1000"}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def pl_atom(value: str) -> str:
    """Return value formatted as a Prolog atom for query strings."""
    if value in QUOTED_ATOMS:
        return f"'{value}'"
    return value


def divider(char="=", width=62):
    print(char * width)


def ask_numbered(prompt: str, options: list[str]) -> str:
    """Present a numbered menu and return the chosen atom string."""
    print(f"\n  {prompt}")
    for i, opt in enumerate(options, 1):
        label = opt.replace("_", " ")
        print(f"    {i:>2}.  {label}")
    while True:
        raw = input("       Enter a number: ").strip()
        if raw.isdigit():
            idx = int(raw)
            if 1 <= idx <= len(options):
                chosen = options[idx - 1]
                print(f"       -> {chosen.replace('_', ' ')}")
                return chosen
        print(f"       Please enter a number between 1 and {len(options)}.")


def get_restaurant_name(prolog: Prolog, rid: str) -> str:
    """Query the Prolog name/2 fact for a display name."""
    results = list(prolog.query(f"name({rid}, Name)"))
    if results:
        return str(results[0]["Name"])
    return rid  # fallback to id if name/2 is missing


# ---------------------------------------------------------------------------
# Core session logic
# ---------------------------------------------------------------------------

def assert_known(prolog: Prolog, attr: str, value: str):
    atom = pl_atom(value)
    prolog.assertz(f"known({attr}, {atom})")


def collect_answers_interactive(prolog: Prolog):
    """Ask all 9 questions via numbered menus and assert answers into Prolog."""
    divider()
    print("  Hyderabad Restaurant Expert System  --  CS152 LBA")
    print("  Residence: At Home Apartments, Kondapur")
    print("  Answer 9 questions to get your recommendation.")
    divider()
    for attr, prompt, options in ASKABLES:
        answer = ask_numbered(prompt, options)
        assert_known(prolog, attr, answer)


def collect_answers_scripted(prolog: Prolog, test_number: int):
    """
    Pre-assert answers for a scripted test case (mirrors test_inputs/2 in Prolog).
    Test 1: south_indian, under_200, veg, breakfast  -> Ram ki Bandi x2 (exact)
    Test 2: hyderabadi, above_1000, non_veg, dinner  -> Firdaus (exact)
    Test 3: north_indian, 200_to_500, veg, dinner    -> Tatva (relaxed: time_available)
    """
    cases = {
        1: [("cuisine",       "south_indian"),
            ("budget",        "under_200"),
            ("dietary_pref",  "veg"),
            ("meal",          "breakfast"),
            ("distance",      "short_ride"),
            ("ambiance",      "street_casual"),
            ("spice_level",   "medium"),
            ("group_size",    "small_group"),
            ("time_available","quick_bite")],

        2: [("cuisine",       "hyderabadi"),
            ("budget",        "above_1000"),
            ("dietary_pref",  "non_veg"),
            ("meal",          "dinner"),
            ("distance",      "any"),
            ("ambiance",      "fine_dining"),
            ("spice_level",   "medium"),
            ("group_size",    "small_group"),
            ("time_available","relaxed")],

        3: [("cuisine",       "north_indian"),
            ("budget",        "200_to_500"),
            ("dietary_pref",  "veg"),
            ("meal",          "dinner"),
            ("distance",      "walking"),
            ("ambiance",      "family_restaurant"),
            ("spice_level",   "mild"),
            ("group_size",    "small_group"),
            ("time_available","quick_bite")],
    }
    if test_number not in cases:
        print(f"No test case {test_number}. Choose 1, 2, or 3.")
        sys.exit(1)

    divider()
    print(f"  TEST CASE {test_number}")
    divider()
    for attr, val in cases[test_number]:
        print(f"  {attr:<20} = {val}")
        assert_known(prolog, attr, val)


def show_results(prolog: Prolog):
    """Query Prolog for matches (exact first, then relaxed) and print them."""
    # Exact match
    direct = list(prolog.query("match(Id, [])"))
    if direct:
        divider("-")
        print(f"  {len(direct)} exact match(es) found")
        divider("-")
        for r in direct:
            rid = str(r["Id"])
            print(f"    * {get_restaurant_name(prolog, rid)}")
        divider()
        return

    # Relaxed match
    relaxed_results = list(prolog.query("relax_and_match(Ids, Relaxed)"))
    if relaxed_results:
        ids     = relaxed_results[0]["Ids"]
        relaxed = relaxed_results[0]["Relaxed"]
        # Convert Prolog list representation to readable string
        relaxed_str = ", ".join(str(x) for x in relaxed)
        divider("-")
        print(f"  No exact match. {len(ids)} result(s) after relaxing: {relaxed_str}")
        divider("-")
        for rid in ids:
            print(f"    * {get_restaurant_name(prolog, str(rid))}")
        divider()
        return

    # No match at all
    divider("-")
    print("  No restaurants match, even after relaxing all soft constraints.")
    print("  Try broadening cuisine, budget, dietary preference, or meal type.")
    divider()


def run(test_number: int | None = None):
    pl_file = os.path.join(os.path.dirname(__file__), "restaurant_expert.pl")
    if not os.path.exists(pl_file):
        print(f"Cannot find restaurant_expert.pl at: {pl_file}")
        sys.exit(1)

    prolog = Prolog()
    prolog.consult(pl_file)
    list(prolog.query("retractall(known(_, _))"))

    if test_number is not None:
        collect_answers_scripted(prolog, test_number)
    else:
        collect_answers_interactive(prolog)

    show_results(prolog)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    test_num = None
    if "--test" in sys.argv:
        idx = sys.argv.index("--test")
        try:
            test_num = int(sys.argv[idx + 1])
        except (IndexError, ValueError):
            print("Usage: python restaurant_frontend.py --test <1|2|3>")
            sys.exit(1)
    run(test_num)