# Screenshot to Code

Screenshot to code, starting from a layout description: headings, paragraphs, and buttons become a single HTML page.

People look this up as `screenshot to code github` when they want source code they can run, read, and change.

## Features

- Each line is a kind and the text.
- Unknown kinds are rejected.
- The page includes a main element.
- Buttons become button elements.

## Quick start

```bash
python screenshot_to_code.py
python test_screenshot_to_code.py
```

## Example

```python
from screenshot_to_code import render
print(render("heading: Hello\nbutton: Start"))
```

## How it fits together

Describe the screenshot as lines like `heading: Hello`. render() returns HTML. A vision model can emit those lines later.

## Limits

This version does not read pixels. It turns a structured reading of the screen into HTML you can open.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
