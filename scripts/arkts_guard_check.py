#!/usr/bin/env python3
"""Quick ArkTS/ETS guard scanner for common AI-generated mistakes.

This is not a replacement for DevEco Studio, ArkTSCheck, or the real compiler.
It catches high-frequency patterns that AI models often copy from JavaScript,
TypeScript, Python, C/C++, Java, React, or Vue into ArkTS.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Rule:
    rule_id: str
    severity: str
    pattern: re.Pattern[str]
    message: str
    fix: str


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    rule_id: str
    severity: str
    message: str
    fix: str
    snippet: str


RULES: tuple[Rule, ...] = (
    Rule(
        "arkts-no-var",
        "error",
        re.compile(r"\bvar\s+[A-Za-z_$]"),
        "Avoid var in ArkTS.",
        "Use block-scoped let or const.",
    ),
    Rule(
        "arkts-no-any-unknown",
        "error",
        re.compile(r"(:\s*(?:any|unknown)\b)|(<\s*(?:any|unknown)\s*>)"),
        "Avoid any and unknown as shortcut types.",
        "Define an interface/class, union type, generic constraint, or Map.",
    ),
    Rule(
        "arkts-no-delete",
        "error",
        re.compile(r"\bdelete\s+"),
        "Avoid delete on object fields.",
        "Use optional fields, null/undefined state, enum state, or Map.delete().",
    ),
    Rule(
        "arkts-no-for-in",
        "error",
        re.compile(r"\bfor\s*\([^)]*\bin\b"),
        "Avoid for...in.",
        "Use for/for...of for arrays or Map iteration for dynamic keys.",
    ),
    Rule(
        "arkts-no-in",
        "error",
        re.compile(r"\bif\s*\([^)]*\s+in\s+[^)]*\)"),
        "Avoid the in operator for property checks.",
        "Model the field statically or use instanceof/type branches.",
    ),
    Rule(
        "arkts-no-with",
        "error",
        re.compile(r"\bwith\s*\("),
        "Avoid with statements.",
        "Use explicit object names or local variables.",
    ),
    Rule(
        "arkts-no-require",
        "error",
        re.compile(r"\brequire\s*\("),
        "Avoid CommonJS require().",
        "Use standard ES module import/export syntax.",
    ),
    Rule(
        "arkts-no-export-assignment",
        "error",
        re.compile(r"\bexport\s*="),
        "Avoid export assignment.",
        "Use named exports or default exports.",
    ),
    Rule(
        "arkts-no-jsx",
        "error",
        re.compile(r"<[A-Z][A-Za-z0-9_]*(?:\s|>|/)"),
        "Avoid JSX/TSX style UI.",
        "Use ArkUI struct + build() + declarative component calls.",
    ),
    Rule(
        "arkts-no-props-by-index",
        "error",
        re.compile(r"\b[A-Za-z_$][\w$]*\s*\[\s*['\"][^'\"]+['\"]\s*\]"),
        "Avoid property access by string index.",
        "Use dot access for fixed fields or Map for dynamic keys.",
    ),
    Rule(
        "arkts-no-func-expressions",
        "error",
        re.compile(r"=\s*function\b"),
        "Avoid function expressions.",
        "Use a typed arrow function or a named function/method.",
    ),
    Rule(
        "arkts-no-generators",
        "error",
        re.compile(r"\bfunction\s*\*|\byield\b"),
        "Avoid generator functions and yield.",
        "Use arrays, explicit iterator classes, async/await, or a state machine.",
    ),
    Rule(
        "arkts-no-func-apply-call-bind",
        "error",
        re.compile(r"\.\s*(?:apply|call|bind)\s*\("),
        "Avoid Function.apply/call/bind.",
        "Call functions directly or model context with class methods/closures.",
    ),
    Rule(
        "arkts-no-prototype-assignment",
        "error",
        re.compile(r"\.\s*prototype\b"),
        "Avoid prototype mutation.",
        "Declare fields and methods directly on classes.",
    ),
    Rule(
        "arkts-no-symbol",
        "error",
        re.compile(r"\bSymbol\s*\("),
        "Avoid Symbol() for dynamic object properties.",
        "Use explicit fields, enum values, or Map keys.",
    ),
    Rule(
        "arkts-no-destruct-decls",
        "error",
        re.compile(r"\b(?:let|const|var)\s*[\{\[]"),
        "Avoid destructuring declarations.",
        "Declare the object/array first, then access fields explicitly.",
    ),
    Rule(
        "arkts-no-destruct-params",
        "error",
        re.compile(r"(?:function\b[^{;\n]*\([^)]*[\{\[])|(?:\([^)]*[\{\[][^\)]*\)\s*=>)"),
        "Avoid destructuring parameters.",
        "Pass a typed parameter object and access fields inside the function body.",
    ),
    Rule(
        "arkts-limited-throw",
        "error",
        re.compile(r"\bthrow\s+(?!new\s+[A-Za-z_$][\w$]*Error\b)(?:['\"\d\{\[])"),
        "Throw only Error instances.",
        "Use throw new Error(message) or an Error subclass.",
    ),
    Rule(
        "arkts-no-untyped-obj-literals",
        "warning",
        re.compile(r"\b(?:let|const)\s+[A-Za-z_$][\w$]*\s*=\s*\{"),
        "Object literal may be missing an explicit context type.",
        "Declare an interface/class and assign with let value: Type = { ... }.",
    ),
    Rule(
        "arkts-no-indexed-signatures",
        "error",
        re.compile(r"\[\s*[A-Za-z_$][\w$]*\s*:\s*(?:string|number)\s*\]\s*:"),
        "Avoid TypeScript index signatures.",
        "Use Map<K,V>, arrays, or explicit fields.",
    ),
    Rule(
        "arkts-no-obj-literals-as-types",
        "error",
        re.compile(r":\s*\{\s*[A-Za-z_$][\w$]*\s*:"),
        "Avoid object-literal type annotations.",
        "Extract an interface or class.",
    ),
    Rule(
        "arkui-avoid-dom-react-vue",
        "warning",
        re.compile(
            r"\b(?:document|window|HTMLElement|localStorage|sessionStorage|"
            r"addEventListener|querySelector|React|Vue|useState|onMounted)\b"
        ),
        "Browser/React/Vue APIs usually do not belong in ArkUI .ets pages.",
        "Use HarmonyOS/ArkUI APIs and declarative ArkUI component structure.",
    ),
)


def strip_comments_and_strings(source: str) -> str:
    """Replace comments and string bodies with spaces while preserving lines."""

    result: list[str] = []
    i = 0
    state = "code"
    quote = ""
    while i < len(source):
        ch = source[i]
        nxt = source[i + 1] if i + 1 < len(source) else ""

        if state == "code":
            if ch == "/" and nxt == "/":
                result.extend((" ", " "))
                i += 2
                state = "line_comment"
                continue
            if ch == "/" and nxt == "*":
                result.extend((" ", " "))
                i += 2
                state = "block_comment"
                continue
            if ch in ("'", '"', "`"):
                result.append(" ")
                quote = ch
                i += 1
                state = "string"
                continue
            result.append(ch)
            i += 1
            continue

        if state == "line_comment":
            result.append("\n" if ch == "\n" else " ")
            if ch == "\n":
                state = "code"
            i += 1
            continue

        if state == "block_comment":
            if ch == "*" and nxt == "/":
                result.extend((" ", " "))
                i += 2
                state = "code"
                continue
            result.append("\n" if ch == "\n" else " ")
            i += 1
            continue

        if state == "string":
            if ch == "\\":
                result.append(" ")
                if nxt:
                    result.append("\n" if nxt == "\n" else " ")
                    i += 2
                else:
                    i += 1
                continue
            result.append("\n" if ch == "\n" else " ")
            if ch == quote:
                state = "code"
            i += 1
            continue

    return "".join(result)


def iter_sources(paths: Iterable[str]) -> Iterable[tuple[str, str]]:
    path_list = list(paths)
    if not path_list:
        yield "<stdin>", sys.stdin.read()
        return

    for raw in path_list:
        path = Path(raw)
        if path.is_dir():
            for child in sorted(path.rglob("*")):
                if child.suffix in {".ets", ".ts"} and child.is_file():
                    yield str(child), child.read_text(encoding="utf-8")
            continue
        yield str(path), path.read_text(encoding="utf-8")


def misplaced_import_findings(file_name: str, clean: str, original_lines: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    seen_code = False
    for line_no, line in enumerate(clean.splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("import "):
            if seen_code:
                findings.append(
                    Finding(
                        file=file_name,
                        line=line_no,
                        rule_id="arkts-no-misplaced-imports",
                        severity="error",
                        message="Static imports should appear before other statements.",
                        fix="Move all static import declarations to the top of the file.",
                        snippet=original_lines[line_no - 1].strip(),
                    )
                )
            continue
        if stripped.startswith(("export ", "@Entry", "@Component", "@Observed")):
            seen_code = True
            continue
        seen_code = True
    return findings


def scan_source(file_name: str, source: str) -> list[Finding]:
    clean = strip_comments_and_strings(source)
    original_lines = source.splitlines()
    clean_lines = clean.splitlines()
    findings: list[Finding] = []

    for line_no, clean_line in enumerate(clean_lines, start=1):
        original = original_lines[line_no - 1] if line_no - 1 < len(original_lines) else ""
        for rule in RULES:
            if rule.pattern.search(clean_line):
                findings.append(
                    Finding(
                        file=file_name,
                        line=line_no,
                        rule_id=rule.rule_id,
                        severity=rule.severity,
                        message=rule.message,
                        fix=rule.fix,
                        snippet=original.strip(),
                    )
                )

    findings.extend(misplaced_import_findings(file_name, clean, original_lines))
    return sorted(findings, key=lambda item: (item.file, item.line, item.rule_id))


def print_text(findings: list[Finding]) -> None:
    if not findings:
        print("ArkTS Guard: no high-frequency ArkTS issues found.")
        return

    print(f"ArkTS Guard: found {len(findings)} potential issue(s).")
    current_file = ""
    for item in findings:
        if item.file != current_file:
            current_file = item.file
            print(f"\n{current_file}")
        print(f"  L{item.line}: [{item.severity}] {item.rule_id}")
        print(f"    {item.message}")
        if item.snippet:
            print(f"    code: {item.snippet}")
        print(f"    fix: {item.fix}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan ArkTS/ETS files for common AI-generated ArkTS mistakes."
    )
    parser.add_argument("paths", nargs="*", help="Files or directories to scan. Reads stdin if omitted.")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--max-findings", type=int, default=200)
    args = parser.parse_args()

    findings: list[Finding] = []
    for file_name, source in iter_sources(args.paths):
        findings.extend(scan_source(file_name, source))
        if len(findings) >= args.max_findings:
            findings = findings[: args.max_findings]
            break

    if args.format == "json":
        print(json.dumps([item.__dict__ for item in findings], ensure_ascii=False, indent=2))
    else:
        print_text(findings)

    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
