.PHONY: test validate render-plan

test:
	PYTHONPATH=. pytest

validate:
	python3 scripts/validate_playbooks.py

render-plan:
	python3 scripts/render_change_plan.py ansible/playbooks/linux_baseline.yml
