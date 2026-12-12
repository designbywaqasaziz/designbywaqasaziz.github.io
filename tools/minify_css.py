"""Regenerate assets/css/main.min.css from main.css. Run after any CSS edit."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
css = (root / "assets/css/main.css").read_text()
css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
css = re.sub(r"\s+", " ", css)
css = re.sub(r"\s*([{}:;,>])\s*", r"\1", css).replace(";}", "}")
(root / "assets/css/main.min.css").write_text(css)
print("main.min.css regenerated", len(css), "bytes")
