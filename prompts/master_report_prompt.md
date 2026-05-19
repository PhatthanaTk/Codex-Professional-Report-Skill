# Master Prompt — Professional Report / Blueprint Generator

Use the Professional Report Skill in this repository.

## Input
Topic: {{TOPIC}}
Goal: {{GOAL}}
Audience: {{AUDIENCE}}
Output Type: {{OUTPUT_TYPE}}
Depth: {{DEPTH}}
Context / Source Material: {{SOURCE_MATERIAL}}
Constraints: {{CONSTRAINTS}}
Preferred Language: {{LANGUAGE}}

## Task
Create a complete professional report that is accurate, structured, and production-ready where applicable.

## Required Output
Generate a Markdown file at:
`output/{{TOPIC_SLUG}}.md`

## Required Sections
1. Title + Context + Year
2. Executive Summary
3. Goal / Problem / Scope
4. Assumptions / Constraints / Out of Scope
5. Key Requirements
6. Research Findings / Evidence Summary
7. Top Options / Solution Alternatives
8. Feature Tables / Comparison Matrix
9. Architecture / Workflow / Process Diagram
10. Recommended Direction
11. Implementation Plan
12. Security / Privacy / Compliance Considerations
13. Operations / Monitoring / Maintenance Plan
14. Risk / Limitation / Trade-off Register
15. Cost / TCO / Hidden Costs
16. Success Metrics / Acceptance Criteria
17. Next Action Checklist
18. Appendix / Glossary / References

## Rules
- Use Markdown.
- Use tables where useful.
- Use Mermaid diagrams where useful.
- Label evidence as Fact, Official Claim, Community Feedback, Analysis, Inference, Assumption, Risk, Unknown.
- Do not invent citations.
- If live research is unavailable, include a “Needs Verification” section.
- Make the report usable as a blueprint, SOP, or slide source.
