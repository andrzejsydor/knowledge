#!/usr/bin/env python3
"""Audit Markdown notes in the knowledge repository against structural rules."""

import argparse
import json
import os
import re
import sys
import urllib.parse
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

SKIP_DIRS = {
    ".git",
    ".obsidian",
    ".agents",
    ".antigravity",
    ".cursor",
    ".github",
    ".devcontainer",
    "node_modules",
}

EXEMPT_PREFIXES = (
    "prompts/",
    "HELP/Templates/",
)

EXEMPT_FILES = {
    "AGENTS.md",
    "GEMINI.md",
    "CLAUDE.md",
}

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
MD_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+(?:\s+\"[^\"]*\")?)\)")
WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")
INLINE_CODE_RE = re.compile(r"`[^`]+`")
TOC_LINK_RE = re.compile(r"^\s*[-*]\s+\[([^\]]+)\]\(#([^)]+)\)\s*$")


def github_slug(heading_text: str) -> str:
    """Compute a GitHub-style heading anchor slug."""
    text = heading_text.strip()
    # Strip trailing closing hashes
    text = re.sub(r"\s+#+\s*$", "", text)
    # Replace markdown links [label](url) -> label
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Strip inline HTML tags and formatting markers
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("`", "")
    text = text.lower()
    # Remove punctuation except spaces and hyphens (approximating GitHub slugger)
    cleaned = []
    for ch in text:
        if ch.isalnum() or ch in (" ", "-"):
            cleaned.append(ch)
    slug = "".join(cleaned).replace(" ", "-")
    return slug


def parse_frontmatter(lines: List[str]) -> Tuple[bool, bool, int]:
    """Return (has_frontmatter, has_non_empty_tags, body_start_idx)."""
    if not lines or lines[0].strip() != "---":
        return False, False, 0

    end_idx = -1
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break

    if end_idx == -1:
        return False, False, 0

    fm_lines = lines[1:end_idx]
    has_tags = False
    in_tags_block = False

    for line in fm_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if re.match(r"^tags\s*:", stripped):
            in_tags_block = True
            after_colon = stripped.split(":", 1)[1].strip()
            if after_colon.startswith("[") and after_colon.endswith("]"):
                inner = after_colon[1:-1].strip()
                if inner:
                    has_tags = True
                in_tags_block = False
            elif after_colon and after_colon not in ("|", ">"):
                has_tags = True
                in_tags_block = False
            continue

        if in_tags_block:
            if stripped.startswith("-"):
                val = stripped[1:].strip()
                if val:
                    has_tags = True
            elif re.match(r"^[A-Za-z0-9_-]+\s*:", stripped):
                in_tags_block = False

    return True, has_tags, end_idx + 1


def strip_inline_code(line: str) -> str:
    """Remove inline backtick spans so regexes ignore code examples."""
    return INLINE_CODE_RE.sub("", line)


def audit_file(file_path: Path, repo_root: Path) -> Dict[str, object]:
    """Audit a single Markdown file and return structured findings."""
    rel_path = file_path.relative_to(repo_root).as_posix()
    errors: List[Dict[str, object]] = []
    warnings: List[Dict[str, object]] = []

    raw = file_path.read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines()

    has_fm, has_tags, body_start = parse_frontmatter(lines)
    if not has_fm:
        errors.append({"code": "missing_frontmatter", "line": 1, "message": "Missing YAML frontmatter"})
    elif not has_tags:
        errors.append({"code": "missing_tags", "line": 1, "message": "Frontmatter missing non-empty 'tags' list"})

    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_open_line = 0

    h1_lines: List[int] = []
    headings: List[Tuple[int, int, str, str]] = []  # (line_no, level, text, slug)
    slug_counts: Dict[str, int] = {}
    all_slugs_exact: Set[str] = set()
    all_slugs_lower: Dict[str, str] = {}

    toc_links: List[Tuple[int, str, str]] = []  # (line_no, label, anchor)
    first_h2_line: Optional[int] = None
    untagged_fences: List[int] = []
    wikilink_lines: List[int] = []

    for idx in range(body_start, len(lines)):
        line_no = idx + 1
        line = lines[idx]

        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            info = fence_match.group(2).strip()
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                fence_open_line = line_no
                if not info:
                    untagged_fences.append(line_no)
            elif marker[0] == fence_char and len(marker) >= fence_len and not info:
                in_fence = False
                fence_char = ""
                fence_len = 0
            continue

        if in_fence:
            continue

        h_match = HEADING_RE.match(line)
        if h_match:
            level = len(h_match.group(1))
            text = h_match.group(2)
            base_slug = github_slug(text)
            count = slug_counts.get(base_slug, 0)
            slug_counts[base_slug] = count + 1
            slug = base_slug if count == 0 else f"{base_slug}-{count}"
            headings.append((line_no, level, text, slug))
            all_slugs_exact.add(slug)
            all_slugs_lower.setdefault(slug.lower(), slug)
            if level == 1:
                h1_lines.append(line_no)
            elif level == 2 and first_h2_line is None:
                first_h2_line = line_no

        # Collect TOC links before the first H2 (or anywhere if TOC is labeled)
        toc_match = TOC_LINK_RE.match(line)
        if toc_match and (first_h2_line is None or line_no < first_h2_line):
            toc_links.append((line_no, toc_match.group(1), toc_match.group(2)))

        clean_line = strip_inline_code(line)

        if WIKILINK_RE.search(clean_line):
            wikilink_lines.append(line_no)

        for is_img, _label, raw_target in MD_LINK_RE.findall(clean_line):
            target = raw_target.split()[0].strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                continue
            if target.startswith("#"):
                continue  # Checked after heading collection if in TOC, or below
            path_part = target.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            decoded = urllib.parse.unquote(path_part)
            resolved = (repo_root / decoded.lstrip("/")) if decoded.startswith("/") else (file_path.parent / decoded)
            if not resolved.exists():
                kind = "broken_image" if is_img else "broken_link"
                errors.append({
                    "code": kind,
                    "line": line_no,
                    "message": f"Target does not exist: {target}",
                })

    if in_fence:
        errors.append({
            "code": "unclosed_code_fence",
            "line": fence_open_line,
            "message": f"Unclosed code fence opened at line {fence_open_line}",
        })

    if len(h1_lines) == 0:
        errors.append({"code": "missing_h1", "line": 1, "message": "Missing '# Title' H1 heading"})
    elif len(h1_lines) > 1:
        errors.append({
            "code": "multiple_h1",
            "line": h1_lines[1],
            "message": f"Multiple H1 headings found at lines {h1_lines}",
        })

    if not toc_links:
        warnings.append({"code": "missing_toc", "line": 1, "message": "No Table of Contents found before first '##' section"})
    else:
        toc_anchors_lower: Set[str] = set()
        for t_line, _t_label, anchor in toc_links:
            toc_anchors_lower.add(anchor.lower())
            if anchor not in all_slugs_exact:
                if anchor.lower() in all_slugs_lower:
                    warnings.append({
                        "code": "toc_anchor_case_mismatch",
                        "line": t_line,
                        "message": f"TOC anchor '#{anchor}' differs in case from '#{all_slugs_lower[anchor.lower()]}'",
                    })
                else:
                    errors.append({
                        "code": "broken_toc_anchor",
                        "line": t_line,
                        "message": f"TOC anchor '#{anchor}' does not match any heading",
                    })

        missing_h2 = [
            text for (_ln, lvl, text, slug) in headings
            if lvl == 2 and slug.lower() not in toc_anchors_lower
        ]
        if missing_h2:
            warnings.append({
                "code": "toc_missing_headings",
                "line": toc_links[0][0],
                "message": f"H2 sections missing from TOC: {', '.join(missing_h2[:5])}"
                + (f" (+{len(missing_h2) - 5} more)" if len(missing_h2) > 5 else ""),
            })

    if untagged_fences:
        warnings.append({
            "code": "untagged_code_fence",
            "line": untagged_fences[0],
            "message": f"Code fence(s) without language tag at line(s): {untagged_fences[:5]}",
        })

    if wikilink_lines:
        warnings.append({
            "code": "wikilink_detected",
            "line": wikilink_lines[0],
            "message": f"Obsidian wiki-link(s) found at line(s): {wikilink_lines[:5]}",
        })

    return {
        "file": rel_path,
        "errors": errors,
        "warnings": warnings,
    }


def collect_markdown_files(repo_root: Path, include_exempt: bool) -> List[Path]:
    """Discover Markdown files in the repository."""
    results: List[Path] = []
    for root, dirs, files in os.walk(repo_root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for fname in sorted(files):
            if not fname.endswith(".md"):
                continue
            fpath = Path(root) / fname
            rel = fpath.relative_to(repo_root).as_posix()
            if not include_exempt and (rel.startswith(EXEMPT_PREFIXES) or rel in EXEMPT_FILES):
                continue
            results.append(fpath)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Markdown notes in the knowledge repository.")
    parser.add_argument("--root", default=None, help="Repository root path (defaults to auto-detected repo root)")
    parser.add_argument("--files", nargs="+", help="Specific Markdown file paths to audit")
    parser.add_argument("--include-exempt", action="store_true", help="Include prompts/ and HELP/Templates/")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="Output format")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings as well as errors")
    args = parser.parse_args()

    if args.root:
        repo_root = Path(args.root).resolve()
    else:
        # script lives at .agents/skills/knowledge-audit/scripts/audit_notes.py
        repo_root = Path(__file__).resolve().parents[4]

    if args.files:
        targets = []
        for f in args.files:
            p = Path(f)
            if not p.is_absolute():
                p = (Path.cwd() / p).resolve()
            if not p.exists():
                print(f"File not found: {f}", file=sys.stderr)
                return 2
            targets.append(p)
    else:
        targets = collect_markdown_files(repo_root, args.include_exempt)

    reports = [audit_file(p, repo_root) for p in targets]
    total_errors = sum(len(r["errors"]) for r in reports)
    total_warnings = sum(len(r["warnings"]) for r in reports)
    clean_files = sum(1 for r in reports if not r["errors"] and not r["warnings"])
    error_files = sum(1 for r in reports if r["errors"])

    if args.format == "json":
        summary = {
            "files_checked": len(reports),
            "clean_files": clean_files,
            "files_with_errors": error_files,
            "total_errors": total_errors,
            "total_warnings": total_warnings,
            "results": reports,
        }
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print(f"Audited {len(reports)} Markdown file(s): {clean_files} clean, {error_files} with errors, "
              f"{total_errors} error(s), {total_warnings} warning(s).\n")
        for r in reports:
            if not r["errors"] and not r["warnings"]:
                continue
            print(f"== {r['file']} ==")
            for e in r["errors"]:
                print(f"  [ERROR] L{e['line']} ({e['code']}): {e['message']}")
            for w in r["warnings"]:
                print(f"  [WARN]  L{w['line']} ({w['code']}): {w['message']}")

    if total_errors > 0 or (args.strict and total_warnings > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
