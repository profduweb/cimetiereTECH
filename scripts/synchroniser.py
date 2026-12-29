"""Met à jour la copie hors ligne du catalogue."""
from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "meta.json").read_text(encoding="utf-8"))
for n, record in enumerate(data, 1):
    if not all(record.get(k) for k in ("compagnie", "nom", "description", "source", "credit")):
        raise ValueError(f"Fiche {n} incomplète")
    if not record["source"].startswith(("https://", "http://")):
        raise ValueError(f"Source invalide à la fiche {n}")

page = root / "index.html"
html = page.read_text(encoding="utf-8")
marker = '<script type="application/json" id="data">'
start = html.index(marker) + len(marker)
end = html.index("</script>", start)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
page.write_text(html[:start] + payload + html[end:], encoding="utf-8")
print(f"{len(data)} fiches synchronisées")
