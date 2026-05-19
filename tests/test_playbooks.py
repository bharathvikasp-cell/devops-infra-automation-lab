from pathlib import Path

from scripts.validate_playbooks import validate_playbook
from scripts.render_change_plan import render


def test_all_playbooks_have_required_structure():
    playbooks = [path for path in Path("ansible/playbooks").glob("*.yml")]

    assert playbooks
    for playbook in playbooks:
        assert validate_playbook(playbook) == []


def test_change_plan_renders_task_names():
    output = render(Path("ansible/playbooks/linux_baseline.yml"))

    assert "Change Plan: linux_baseline.yml" in output
    assert "Install baseline packages" in output
    assert "Configure SSH password authentication setting" in output
