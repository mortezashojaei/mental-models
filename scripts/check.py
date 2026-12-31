"""Check model structure and cross-references using only the standard library."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    models = json.loads(read("index.json"))["models"]
    readme = read("README.md")
    headings = re.findall(r"^## .+$", read("TEMPLATE.md"), re.M)
    paths = {p.relative_to(ROOT).as_posix() for p in ROOT.glob("models/**/*.md")}
    require(len({m["id"] for m in models}) == len(models), "Duplicate ID")
    require(paths == {m["path"] for m in models}, "Index and files disagree")
    require(f"{len(models)} short guides" in readme, "Update README count")
    for m in models:
        path = m["path"]
        key, category = m["id"], m["category"]
        require(path == f"models/{category}/{key}.md", path)
        body = read(path)
        require(body.startswith(f"---\nid: {key}\ncategory: {category}\n---"), path)
        require(f"# {m['title']}\n" in body, path)
        require(f"| [{m['title']}]({path}) |" in readme, path)
        require(m["description"] in body, path)
        require(m["when"].removeprefix("When ") in body, path)
        require(re.findall(r"^## .+$", body, re.M) == headings, path)
        require(re.search(r"```mermaid\nflowchart [A-Z]+\n[^`]*-->[^`]*\n```", body), path)
        require("## AI instruction\n\n> " in body, path)
    for target in re.findall(r"\]\(([^)]+)\)", readme):
        if target.startswith("#"):
            anchors = {h.lower().replace(" ", "-") for h in re.findall(r"^### (.+)$", readme, re.M)}
            require(target[1:] in anchors, target)
        elif "://" not in target:
            require((ROOT / target).is_file(), target)
    print(f"Checked {len(models)} models in {len({m['category'] for m in models})} categories.")


if __name__ == "__main__":
    main()
