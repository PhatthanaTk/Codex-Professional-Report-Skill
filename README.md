# Codex Professional Report Skill Pack

A reusable Codex skill/template pack for generating professional, complete, production-ready reports from any topic, requirement, plan, interest area, or knowledge domain.

## What this pack helps Codex create
- Research & Compare Reports
- Technical Blueprints
- Production-Ready Architecture Reports
- Project Proposals
- Executive Summaries
- SOPs / Runbooks / Manuals
- Knowledge Guides
- Risk / Security / Governance Reports
- Implementation Plans
- Decision Matrices

## How to use with Codex
1. Create a GitHub repository or add this folder to an existing documentation repository.
2. Keep `AGENTS.md` at the repository root so Codex can read the persistent report-writing rules.
3. Ask Codex using one of the prompts in `/prompts`.
4. Place any source notes, screenshots, transcripts, or rough requirements under `/input` if you create that folder.
5. Ask Codex to generate the report into `/output/<topic-name>.md`.
6. Review assumptions, evidence labels, recommendations, and checklists before using the report externally.

## Recommended Codex prompt
```text
Use the Professional Report Skill in this repository.
Topic: <insert topic>
Goal: <what the report must help me decide or execute>
Audience: <executive / technical team / beginner / stakeholder / mixed>
Output type: <Research Compare / Technical Blueprint / SOP / Project Proposal / Hybrid>
Depth: <brief / standard / enterprise / production-ready>
Source material: <paste notes or point to files>

Create a complete Markdown report under output/<topic-slug>.md.
Follow AGENTS.md strictly. Include assumptions, risks, comparison table, recommendation, execution plan, and checklist.
```

## Suggested folders
```text
.
├── AGENTS.md
├── README.md
├── prompts/
├── templates/
├── schemas/
├── checklists/
├── examples/
├── tools/
└── docs/
```

## Quality principle
A good report must help the reader do at least one of these:
- Decide
- Build
- Approve
- Operate
- Troubleshoot
- Govern
- Communicate
