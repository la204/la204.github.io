"""Download images listed in _data/*.yml (fields img/img_src, banner/banner_src)
into the repo when the local file is missing. Run by .github/workflows/fetch-images.yml."""
import pathlib, sys, urllib.request, yaml

root = pathlib.Path(__file__).resolve().parent.parent
pairs = []

def walk(node):
    if isinstance(node, dict):
        for key in ("img", "banner"):
            src = node.get(key + "_src")
            if src and node.get(key):
                pairs.append((node[key], src))
        for v in node.values():
            walk(v)
    elif isinstance(node, list):
        for v in node:
            walk(v)

for f in sorted((root / "_data").glob("*.yml")):
    walk(yaml.safe_load(f.read_text(encoding="utf-8")))

failed = 0
for path, src in pairs:
    dest = root / path.lstrip("/")
    if dest.exists():
        continue
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            dest.write_bytes(r.read())
        print("saved", path)
    except Exception as e:
        failed += 1
        print("FAILED", path, e, file=sys.stderr)
print(f"{len(pairs)} images listed, {failed} failed")
