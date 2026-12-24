---
name: knowledge-review
description: >-
  Review existing technical notes for accuracy, outdated versions or practices,
  readability, table/diagram opportunities, and alignment with repository style.
  Use when asked to review, modernize, or improve an existing knowledge base note.
---

# Knowledge Note Technical Review

Use this skill when asked to review, critique, or modernize an existing note in the repository.

## Review Checklist

1. **Technical Accuracy & Currency**
   - Check versions, CLI flags, APIs, framework defaults, and best practices (e.g., Java/Spring Boot, Docker, Kubernetes, AWS, Kafka).
   - Flag deprecated approaches, security pitfalls, or misleading statements.

2. **Information Density & Scannability**
   - Identify walls of text that would work better as bullet lists, comparison tables, or Mermaid diagrams.
   - Ensure long code snippets are wrapped in `<details>` blocks and fenced blocks specify language tags.

3. **Structural Compliance**
   - Run the audit script on the target file:
     ```bash
     python3 .agents/skills/knowledge-audit/scripts/audit_notes.py --files path/to/note.md
     ```
   - Verify YAML frontmatter `tags`, single `# Title`, synchronized TOC, `## Summary`, and valid relative links.

4. **Output Format**
   - Present findings grouped by: **Accuracy / Outdated Info**, **Structure & Formatting**, and **Suggested Additions**.
   - Reference exact sections or line numbers, and ask before rewriting large sections if the scope wasn't pre-approved.
