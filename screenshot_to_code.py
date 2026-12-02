"""Turn a layout description into HTML."""
from __future__ import annotations
import html

def render(spec: str) -> str:
    rows = [line.strip() for line in spec.splitlines() if line.strip()]
    if not rows:
        raise ValueError("layout required")
    parts = ["<main>"]
    for row in rows:
        if ":" not in row:
            raise ValueError("each line needs a kind")
        kind, text = row.split(":", 1)
        kind = kind.strip().lower()
        label = html.escape(text.strip())
        if not label:
            raise ValueError("empty text")
        if kind == "heading":
            parts.append(f"<h1>{label}</h1>")
        elif kind == "text":
            parts.append(f"<p>{label}</p>")
        elif kind == "button":
            parts.append(f"<button>{label}</button>")
        else:
            raise ValueError("kind must be heading, text, or button")
    parts.append("</main>")
    return "\n".join(parts)

def main() -> None:
    print(render("heading: Hello\nbutton: Start"))

if __name__ == "__main__":
    main()
