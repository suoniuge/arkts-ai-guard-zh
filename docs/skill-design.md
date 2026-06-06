# Skill Design

## Why This Repository Exists

This repository ships one installable Codex skill: `arkts-ai-guard-zh`.

It is the Chinese version of ArkTS AI Guard. The English version is maintained in a separate repository so the two language editions can be installed, versioned, and uploaded independently.

## Structure

The skill keeps `SKILL.md` concise and places detailed material in `references/`:

- `error-catalog` maps ArkTS rule names and error codes to causes and fixes.
- `language-comparison` prevents AI from importing Python, C, C++, Java, or JavaScript habits into ArkTS.
- `self-review` gives the AI a required checklist before returning code.
- `scripts/arkts_guard_check.py` provides a deterministic quick scan for high-frequency AI-generated ArkTS mistakes.

This follows progressive disclosure: the skill body gives the workflow, and detailed references are loaded only when needed.

## Intended Behavior

When asked to write ArkTS/ETS, the AI should:

1. Identify the file type and HarmonyOS scenario.
2. Prefer static object models and explicit types.
3. Avoid unsupported TypeScript/JavaScript dynamic features.
4. Use ArkUI syntax for UI code.
5. Self-review before returning code.
6. When local `.ets` / `.ts` files exist, run the quick scanner and fix reported errors before returning.
7. If a compiler error is provided, map the rule or error code to a fix and explain the correction.

## Validation

`scripts/validate-skill.sh` validates the skill metadata, required files, and scanner behavior. The scanner is tested against both a safe reference example and a deliberately invalid ArkTS sample.
