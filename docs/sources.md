# Sources

Checked on 2026-06-06.

## Huawei Developer Sources

- Huawei Developer ArkTS Chinese overview: https://developer.huawei.com/consumer/cn/arkts/
- Huawei Developer ArkTS getting started: https://developer.huawei.com/consumer/cn/arkts/devstart/
- Huawei Developer ArkTS English overview: https://developer.huawei.com/consumer/en/arkts/
- Huawei Developer TypeScript-to-ArkTS adaptation rules: https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/typescript-to-arkts-migration-guide

## Extracted Official Facts Used

- ArkTS is HarmonyOS's application development language and is based on TypeScript syntax and ecosystem.
- ArkTS strengthens static checking and type inference rules to improve robustness, stability, and runtime performance.
- ArkTS supports declarative UI with ArkUI, state management, rendering control, TaskPool, Worker, Sendable, standard libraries, and modular development.
- ArkTS restricts TypeScript features that reduce correctness or add runtime overhead.
- Huawei's adaptation-rule document exposes ArkTS rule names and error codes such as `arkts-no-var` / `10605005`, `arkts-no-any-unknown` / `10605008`, and `arkts-no-untyped-obj-literals` / `10605038`.

## Interpretation Boundary

The skill's error catalog preserves official rule names and error codes, but the root-cause notes, AI guardrails, and cross-language migration advice are original summaries intended to help AI produce safer ArkTS code.

