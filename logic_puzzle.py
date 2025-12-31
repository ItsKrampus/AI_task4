from __future__ import annotations

import itertools
from typing import Callable, Dict, List

PEOPLE = ["Alex", "Sam", "Leah"]
MONTHS = ["June", "July", "August"]
Model = Dict[str, str]
Constraint = Callable[[Model], bool]


def all_models() -> List[Model]:
    models: List[Model] = []
    for perm in itertools.permutations(MONTHS, len(PEOPLE)):
        m = {p: month for p, month in zip(PEOPLE, perm)}
        models.append(m)
    return models


def filter_models(models: List[Model], constraints: List[Constraint]) -> List[Model]:
    return [m for m in models if all(c(m) for c in constraints)]


def main() -> None:
    base_models = all_models()
    print(f"Base knowledge (all different months): {len(base_models)} models\n")

    # Constraints in the required order:
    c1: Constraint = lambda m: m["Sam"] in ("July", "June")
    c2: Constraint = lambda m: m["Alex"] != "July"
    c3: Constraint = lambda m: m["Leah"] == "August"
    c4: Constraint = lambda m: m["Sam"] != "August"

    ordered = [
        ("1) Sam is born in July or in June", c1),
        ("2) Alex is not born in July", c2),
        ("3) Leah is born in August", c3),
        ("4) Sam is not born in August", c4),
    ]

    active: List[Constraint] = []
    current = base_models

    for i, (label, cons) in enumerate(ordered, start=1):
        active.append(cons)
        current = filter_models(base_models, active)

        print(f"After adding constraint {i}: {label}")
        print(f"  Models remaining: {len(current)}")

        if len(current) == 0:
            print("  Contradiction: no valid models remain.\n")
            break

        if len(current) == 1:
            sol = current[0]
            print("  Unique solution found:")
            for person in PEOPLE:
                print(f"    {person}: {sol[person]}")
            print(f"\n=> {i} constraint(s) were necessary to uniquely assign everyone.\n")
            break
        else:
            print(f"  Example remaining model: {current[0]}\n")

    else:
        print("No unique solution after all constraints (more information would be needed).")


if __name__ == "__main__":
    main()
