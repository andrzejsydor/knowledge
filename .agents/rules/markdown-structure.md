# Knowledge Base Markdown Rules

These rules align with `.antigravity/rules/markdown-structure.md`, `.cursor/rules/markdown-structure.mdc`, and `.github/copilot-instructions.md`.

## Markdown File Structure

Every knowledge base note (`.md` outside `prompts/` and `HELP/Templates/`) should follow this structure:

1. **YAML Frontmatter** (required)
   - Must appear at line 1 and include a `tags` array with relevant topics:
   ```yaml
   ---
   tags:
     - Topic1
     - Topic2
   ---
   ```

2. **Main Heading** (required)
   - Single `# Title` at the top after frontmatter (avoid multiple `#` H1 headings or `#Tag` syntax inside headings).

3. **Table of Contents** (required)
   - Placed directly after the main heading, wrapped between `---` horizontal rules.
   - Use standard Markdown links to kebab-case GitHub-style section anchors:
   ```markdown
   ---
   - [Summary](#summary)
   - [Section 1](#section-1)
   - [Section 2](#section-2)
     - [Subsection](#subsection)
   - [Links](#links)
   ---
   ```

4. **Summary Section** (recommended)
   - `## Summary` directly after the Table of Contents with a brief overview of what the note covers.

5. **Content Sections**
   - Use `##` for main sections and `###` for subsections; keep heading hierarchy clean (avoid skipping levels).
   - Prefer tables for comparisons and structured trade-offs.
   - Always specify a language on fenced code blocks (e.g., `java`, `yaml`, `bash`, `sql`, `mermaid`).
   - Use `<details>` tags for collapsible long code examples.
   - Use horizontal rules `---` sparingly to separate major logical sections.

6. **Links & Assets**
   - Use relative Markdown links (`./file.md`, `../folder/file.md`) for internal files and images.
   - Avoid Obsidian wiki-links (`[[Page]]`) unless the user explicitly asks for them.
   - Place external references in a `## Links` section at the bottom when relevant.

## Editing Checklist

When creating or editing a note:
- Verify YAML frontmatter is valid and contains `tags`.
- Verify there is exactly one `# Title`.
- Add or synchronize the Table of Contents with all `##` / `###` headings (ignoring headings inside code fences).
- Confirm all relative links and image paths resolve to existing files.
- Run `python3 .agents/skills/knowledge-audit/scripts/audit_notes.py --files <edited-file>` after edits.
