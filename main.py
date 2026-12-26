"""Write the one-line pancake recipe entry to entry.txt.

The recipe's trick is its order: rest the batter first so the flour
hydrates, then fold the baking powder in last so its lift is still
fresh when the pancakes hit the pan.
"""

import os

# Locked entry text: one sentence, 199 characters, no trailing space.
ENTRY = "Stir 1 cup flour to 3/4 cup milk, 1 egg, 2 tbsp melted butter, 1 tbsp sugar, pinch salt; rest 8 min, fold in 2 tsp baking powder last for lift, cook medium-low till bubbles pop, edges set, flip once."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
