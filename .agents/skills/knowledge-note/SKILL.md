---
name: knowledge-note
description: >-
  Create or update knowledge base Markdown notes following repository structure,
  frontmatter, Table of Contents, diagramming, and cross-linking conventions.
  Use when asked to add a new note, expand a topic, or reorganize a Markdown page.
---

# Knowledge Note Workflow

Use this skill whenever creating a new note or substantially updating an existing note in the `knowledge` repository.

## Steps

1. **Check Existing Coverage**
   - Search the repository for existing notes, folder `README.md` indexes, or related topics before creating a new file so content is not duplicated.
   - Determine the appropriate directory (`Architecture/`, `AWS/`, `AI/`, `design-pattern/`, `dev/`, `Kafka/`, `Kubernetes/`, `System-Design/`, `Terminal/`, or root).

2. **Follow the Canonical Note Structure**
   - Use [note-template.md](./references/note-template.md) as the starting skeleton.
   - Required elements:
     - YAML frontmatter with a `tags` list.
     - Single `# Title` after frontmatter.
     - Synchronized Table of Contents wrapped in `---` with kebab-case `#anchor` links.
     - `## Summary` section right after the Table of Contents.
   - Formatting preferences:
     - Favor concise bullet points, cheatsheets, and Markdown comparison tables over long prose.
     - Specify a language on every fenced code block (`java`, `yaml`, `bash`, `sql`, `mermaid`, etc.).
     - Wrap long code examples in `<details><summary>...</summary>...</details>`.
     - Use standard relative Markdown links (`./file.md`, `../folder/file.md`) instead of Obsidian wiki-links (`[[...]]`).

3. **Update Navigation & Assets**
   - If adding a new note inside a topic folder or root, check whether [README.md](../../../README.md) or the folder's `README.md` should link to the new note (only add links where indexes already exist and it makes sense).
   - Store any non-Mermaid diagram images in the topic's media directory (e.g., `Architecture/Architecture_Media/` or `Kafka/media/`).

4. **Verify With the Audit Script**
   - Run the audit script on every created or modified Markdown file:
     ```bash
     python3 .agents/skills/knowledge-audit/scripts/audit_notes.py --files path/to/note.md
     ```
   - Fix any frontmatter, heading, TOC anchor, or broken relative link issues reported before finishing.
