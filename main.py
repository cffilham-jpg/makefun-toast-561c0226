"""Write and verify one deterministic midnight toast recipe.
Kimchi and cheddar pair tangy heat with molten cheese and crisp bread.
"""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = """Kimchi-Cheddar Crunch Toast
1 thick slice sourdough. 4 ingredients: 1 tbsp soft butter, 60g grated cheddar, 2 tbsp chopped kimchi squeezed dry, 1 tsp sesame seeds.
1. Butter both sides of the bread. 2. Pan on medium: toast 2 min until golden. 3. Flip; pile kimchi, then cheddar. 4. Lid on 1 min until the cheese melts into bubbling puddles. 5. Sesame on top; eat while the edges still crackle.
Buttery crunch, salty cheese pull, kimchi tang and heat in every bite."""
CHAR_LIMIT = 600


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        out = Path("out")
        out.mkdir(parents=True, exist_ok=True)
        return out
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-toast-561c0226-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("entry.txt differs from the selected recipe")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt must contain between 1 and 600 characters")
    if text.strip() == "":
        raise ValueError("entry.txt contains only whitespace")
    if text.endswith("\n"):
        raise ValueError("entry.txt has a forbidden trailing newline")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
