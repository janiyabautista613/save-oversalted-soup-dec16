#!/usr/bin/env python3
"""Write the oversalted-soup rescue plan to the entry file."""

import os
from pathlib import Path

ENTRY = """1. Ladle out one-third of the broth (about 3 cups), leaving the vegetables; freeze it as seasoning, so nothing is wasted.
2. Add 2 1/2 cups hot water, 1 potato in 1/2-inch dice, and 1 finely chopped carrot. Simmer 12 minutes, stirring twice.
3. Stir in 1 cup frozen peas or corn; simmer 3 minutes, then taste. Still too salty? Swap another cup of broth for 1 cup hot water.
4. Off the heat, add 2 teaspoons lemon juice or vinegar, 1 teaspoon sugar, and 1 tablespoon olive oil or butter. Serve with plain bread.
Why it works: replacing salty broth and adding unsalted bulk dilutes the salt, while acid, sweetness, and fat soften its bite.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
