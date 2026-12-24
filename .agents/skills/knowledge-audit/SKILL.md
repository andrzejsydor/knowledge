---
name: knowledge-audit
description: >-
  Audit Markdown notes in the knowledge repository for compliance with frontmatter,
  heading hierarchy, Table of Contents anchor sync, relative links, code fences,
  and GitHub/Obsidian compatibility. Use when verifying note quality or checking
  the repository for structural issues.
---

# Knowledge Base Audit

Use this skill to validate individual Markdown files or the entire knowledge base against `.agents/rules/markdown-structure.md`.

## Steps

1. **Run the Audit Script**
   - Audit the whole repository (excluding exempted `prompts/` and `HELP/Templates/` by default):
     ```bash
     python3 .agents/skills/knowledge-audit/scripts/audit_notes.py
     ```
   - Audit specific files:
     ```bash
     python3 .agents/skills/knowledge-audit/scripts/audit_notes.py --files path/to/file1.md path/to/file2.md
     ```
   - Output machine-readable JSON when aggregating or filtering:
     ```bash
     python3 .agents/skills/knowledge-audit/scripts/audit_notes.py --format json
     ```

2. **Interpret Findings**
   - **Errors** (fix on files you create or edit):
     - `missing_frontmatter` / `missing_tags`: Missing YAML frontmatter or empty `tags` list.
     - `missing_h1` / `multiple_h1`: Missing `# Title` or more than one H1 heading.
     - `broken_link` / `broken_image`: Relative link or image path does not resolve to an existing file.
     - `broken_toc_anchor`: A `#anchor` link in the Table of Contents does not match any heading in the note.
     - `unclosed_code_fence`: A fenced code block was opened without a matching closing fence.
   - **Warnings** (improve when touching a note):
     - `missing_toc`: No Table of Contents found before the first `##` section.
     - `toc_missing_headings`: Top-level `##` sections exist that are not listed in the TOC.
     - `toc_anchor_case_mismatch`: TOC anchor differs in casing from GitHub's lowercase anchor.
     - `untagged_code_fence`: Fenced code block without a language identifier.
     - `wikilink_detected`: Obsidian `[[...]]` link used instead of a standard Markdown relative link.

3. **Respect Editing Scope**
   - Do not modify unrelated notes solely to fix legacy warnings unless the user explicitly asks to clean up existing files.
