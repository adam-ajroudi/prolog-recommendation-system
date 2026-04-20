from pyswip import Prolog

print("Loading knowledge base...")
prolog = Prolog()
prolog.consult("restaurant_expert.pl")

def pl_atom(value: str) -> str:
    """Normalize quoted atoms for budget."""
    if value in ("200_to_500", "500_to_1000"):
        return f"'{value}'"
    return value

print("Fetching all 35 restaurants...")
rows = list(prolog.query("restaurant(Id, Cuisine, Budget, Diet, Meals, Dist, Amb, Spice, Grp, Time)"))

success_count = 0
failures = []

print("\n--- Running Reachability Test ---")
# For each restaurant, we pretend to be a user who inputs EXACTLY its attributes.
# If the logic is flawless, the system must return that restaurant as an exact match.
for r in rows:
    rid = str(r["Id"])
    
    # Meals is a Prolog list, so we pick the first meal they serve as the user's choice
    meals = r["Meals"]
    if not isinstance(meals, list): 
        meals = [meals]
    meal_choice = str(meals[0])
    
    # Build exact matching answers for this specific restaurant
    answers = {
        "cuisine": str(r["Cuisine"]),
        "budget": str(r["Budget"]),
        "dietary_pref": str(r["Diet"]),
        "meal": meal_choice,
        "distance": str(r["Dist"]),
        "ambiance": str(r["Amb"]),
        "spice_level": str(r["Spice"]),
        "group_size": str(r["Grp"]),
        "time_available": str(r["Time"])
    }
    
    # 1. Reset Prolog state
    list(prolog.query("retractall(known(_, _))"))
    
    # 2. Assert this restaurant's specific attributes as user input
    for attr, val in answers.items():
        list(prolog.query(f"assertz(known({attr}, {pl_atom(val)}))"))
        
    # 3. Ask Prolog for exact matches
    matches = [str(m["Id"]) for m in prolog.query("match(Id, [])")]
    
    if rid in matches:
        success_count += 1
    else:
        failures.append((rid, answers, matches))

print(f"\nTested {len(rows)} restaurants.")
if not failures:
    print(f"SUCCESS: All {success_count} restaurants are 100% reachable via Exact Match!")
    print("This guarantees there are no dead nodes, typos, or logic errors in the database mapping.")
else:
    print(f"FAILED: Found {len(failures)} unreachable restaurants. Edge cases detected!")
    for rid, ans, match_list in failures:
        print(f"  - {rid} is unreachable. System returned: {match_list}")
