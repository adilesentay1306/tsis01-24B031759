#!/bin/sh
# Run inside the repository folder tsis01-24B031759, after all <<markers>> are filled and check_ready.py says READY.
set -e
[ -d .git ] || { git init; git branch -M main; }
git add README.md AGENTS.md LICENSES.md .gitignore && git commit -m "Add README, agent instructions and licence table"
git add docs/01_requirements.md docs/02_content_privacy.md docs/requirements.csv && git commit -m "Add requirements baseline, backlog and privacy review"
git add src && git commit -m "Add three-language website source"
git add docs/03_design.md docs/diagrams && git commit -m "Add design, diagrams and wireframes"
git add docs/evidence docs/tests.csv docs/04_testing.md && git commit -m "Add automated tests, test results and evidence"
git add docs/05_ai_review.md ai && git commit -m "Add AI exchanges and agentic review"
git add docs/06_deployment.md docs/07_reflection.md docs/08_checkpoints.md submission submission.json && git commit -m "Add deployment evidence, reflection and submission package"
git status --short
echo "Now: git remote add origin https://github.com/adilesentay1306/tsis01-24B031759.git ; git push -u origin main ; git tag v1.0 ; git push origin v1.0 ; git rev-parse v1.0"
