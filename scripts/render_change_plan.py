import sys
from pathlib import Path

import yaml


def render(path: Path) -> str:
    plays = yaml.safe_load(path.read_text())
    lines = [f"Change Plan: {path.name}", ""]
    for play in plays:
        lines.append(f"Play: {play['name']}")
        lines.append(f"Hosts: {play['hosts']}")
        for task in play.get("tasks", []):
            lines.append(f"- {task['name']}")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("ansible/playbooks/linux_baseline.yml")
    print(render(target))
