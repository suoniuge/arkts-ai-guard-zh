# ArkTS AI Guard 中文版

面向 Codex 的 ArkTS/ETS 防错 Skill，帮助 AI 在编写纯血鸿蒙代码时减少语法错误、类型错误和 ArkTSCheck 规则违规。

作者/维护者：`suoniuge`（个人开发者）

## 这个 Skill 解决什么问题

AI 经常会把 Python、C、C++、Java、JavaScript 或宽松 TypeScript 的习惯带进 ArkTS，例如：

- 使用 `any`、`unknown`、`var`；
- 运行时给对象加字段或删除字段；
- 使用 `delete`、`in`、`for...in`、`prototype`、`Symbol()`；
- 写 JSX、DOM 或 React/Vue 风格 UI；
- 忘记给对象字面量、数组、函数返回值、组件状态补类型；
- 遇到 ArkTS 错误码后只猜测，不会按规则名定位原因。

这个 Skill 把华为官方 ArkTS 适配规则压缩成 AI 可执行的防错清单、错误目录和修复流程。

## 仓库结构

```text
.
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── error-catalog.zh-CN.md
│   ├── language-comparison.zh-CN.md
│   └── self-review.zh-CN.md
├── docs/
│   ├── skill-design.md
│   └── sources.md
├── examples/
│   └── bad-to-good.ets
└── scripts/
    └── validate-skill.sh
```

## 本地安装

```bash
mkdir -p ~/.codex/skills
cp -R . ~/.codex/skills/arkts-ai-guard-zh
```

安装后重启 Codex。

## 校验

```bash
./scripts/validate-skill.sh
```

## 来源

主要依据华为开发者联盟 ArkTS 官方页面和“从 TypeScript 到 ArkTS 的适配规则”。本仓库保留规则名和错误码，但解释、修复建议和跨语言迁移说明是面向 AI 编程场景重新总结的内容。

