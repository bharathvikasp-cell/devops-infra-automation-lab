from pathlib import Path

import yaml

REQUIRED_KEYS = {"name", "hosts", "tasks"}


def validate_playbook(path: Path) -> list[str]:
    errors: list[str] = []
    documents = yaml.safe_load(path.read_text())
    if not isinstance(documents, list):
        return [f"{path}: playbook must be a list of plays"]
    for index, play in enumerate(documents, start=1):
        missing = REQUIRED_KEYS - set(play)
        if missing:
            errors.append(f"{path}: play {index} missing keys {sorted(missing)}")
        if not isinstance(play.get("tasks", []), list):
            errors.append(f"{path}: play {index} tasks must be a list")
    return errors


def main() -> None:
    playbook_dir = Path("ansible/playbooks")
    playbooks = [path for path in playbook_dir.glob("*.yml") if not path.name.endswith(".j2")]
    errors: list[str] = []
    for playbook in playbooks:
        errors.extend(validate_playbook(playbook))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"validated {len(playbooks)} playbooks")


if __name__ == "__main__":
    main()
