# Repository Agent Harness (`knowledge`)

This repository is a **Personal Knowledge Base / Obsidian Vault** maintained in GitHub-compatible Markdown. Core topics include Java, JVM, Spring Boot, Microservices, System Design, Architecture, Databases, Kafka, Kubernetes, Docker, AWS, AI, and developer tooling.

## Repository Map

- **Root notes**: Topic guides and indexes (`README.md`, `AI.md`, `BOOKS.md`, `Databases.md`, `MacOS.md`, `Microservices.md`, `Note-Taking.md`, `Performance.md`, `Problems.md`, `SECURITY.md`, `SQL_vs_NoSQL.md`, `TESTS.md`, `Tasks.md`, `AWESOME.md`).
- **`Architecture/`**: Architecture fundamentals, DDD, CQRS, patterns, Human-Friendly IDs, `System_Design/`, and `Architecture_Media/`.
- **`AWS/`**: AWS notes (`AWS.md`).
- **`AI/`**: AI concepts and comparisons (`mcp-vs-rag-vs-ai-agents.md`).
- **`design-pattern/`**: Design patterns, messaging patterns, and Saga.
- **`dev/`**: Java, JVM, GC, Spring, Spring Security/OAuth2/JWT, Spring Session, Hibernate, SQL mapping, Docker, Git, OKTA, API versioning, and `IntelliJ/`.
- **`Kafka/`**: Kafka guides, comparisons (RabbitMQ, Redis Streams, Pulsar), and `media/`.
- **`Kubernetes/`**: Kubernetes, Services, `Helm/`, and `ckad/` exam notes.
- **`System-Design/`**: System design notes (`System_Design.md`).
- **`Terminal/`**: Terminal notes (`Terminal.md`).
- **`HELP/`**: Obsidian, Mermaid, Markdown formatting references, and `HELP/Templates/`.
- **`prompts/`**: Standalone AI prompt templates (`english_practice.md`, `java_practise.md`, `youtube_summary.md`).

## Instruction & Rule Sources

Keep rules synchronized when updating project conventions:

- **Antigravity / Universal**: `AGENTS.md` (this file), `.agents/rules/`, and `.agents/skills/`
- **Legacy Antigravity path**: `.antigravity/rules/markdown-structure.md`
- **Cursor**: `.cursor/rules/markdown-structure.mdc`
- **GitHub Copilot**: `.github/copilot-instructions.md`

## Core Conventions

1. **Standard Markdown Note Structure** (enforced by `.agents/rules/markdown-structure.md`):
   - **YAML frontmatter** with a `tags` list at the top of the file.
   - **Single `# Title`** heading immediately after frontmatter.
   - **Table of Contents** wrapped in `---` rules using kebab-case `#anchor` links synchronized with headings.
   - **`## Summary`** section briefly explaining scope, followed by `##` / `###` sections, comparison tables, fenced code blocks with language tags, and `## Links`.
2. **GitHub & Obsidian Compatibility**:
   - Prefer standard relative Markdown links (`./folder/file.md`, `../file.md`) over Obsidian wiki-links (`[[...]]`) unless explicitly requested.
   - Place diagrams in Mermaid (` ```mermaid `) or store image assets in the topic's media folder (e.g., `Architecture/Architecture_Media/`, `Kafka/media/`).
3. **Writing Style**:
   - Prioritize concise cheatsheets, bullet points, comparison tables, and minimal focused code examples over long prose.
   - Use `<details>` blocks for long collapsible code snippets.
4. **Exemptions**:
   - `prompts/` files are raw prompt templates and do not require YAML frontmatter or a TOC.
   - `HELP/Templates/` contains Obsidian template placeholders (e.g., `{{title}}`).
   - Do not modify `.obsidian/` state files unless explicitly asked.

## Skills & Verification Harness

Project skills live in `.agents/skills/`:

- **`knowledge-note`** (`.agents/skills/knowledge-note/SKILL.md`): Create or update notes following vault conventions, cross-linking, and index updates.
- **`knowledge-audit`** (`.agents/skills/knowledge-audit/SKILL.md`): Audit Markdown notes for missing frontmatter, H1 count, TOC anchor drift, broken relative links/assets, wiki-links, and unclosed code fences.
- **`knowledge-review`** (`.agents/skills/knowledge-review/SKILL.md`): Perform technical accuracy, freshness, and readability reviews on existing notes.

### Verification Command

After creating or editing Markdown notes, verify changed files (or the whole repository) using the audit script:

```bash
python3 .agents/skills/knowledge-audit/scripts/audit_notes.py --files path/to/note.md
python3 .agents/skills/knowledge-audit/scripts/audit_notes.py
```

## Editing Guardrails

- Make targeted edits only to files relevant to the user's request; do not mass-reformat unrelated historical notes unless asked.
- Never commit, push, or delete untracked files without explicit user confirmation.
