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

## 适合什么模型

推荐用于：

- `GPT-5.5`：最适合复杂 ArkTS/ArkUI 页面生成、跨文件修复、从 Python/C/C++/Java 迁移到 ArkTS。
- `GPT-5.4`：适合日常 ArkTS 代码生成、报错分析、单文件或小模块修复。
- `GPT-5.4-mini`：适合快速检查简单 ArkTS 语法错误、按错误码查询修复方向。

其他模型也可以使用，但建议模型具备：

- 能读懂 TypeScript/ArkTS 静态类型；
- 能处理 1,000 行以上代码上下文；
- 能按规则名、错误码和修复清单执行自检；
- 不会把 React/Vue/DOM/Node.js 写法混进 ArkUI `.ets` 页面。

## 如何使用

### 方式一：在 Codex 中显式调用

```text
使用 $arkts-ai-guard-zh 帮我写一个 HarmonyOS ArkTS 页面，要求生成前先自检。
```

```text
使用 $arkts-ai-guard-zh 修复这个 ArkTS 报错：10605005 / arkts-no-var。
```

```text
使用 $arkts-ai-guard-zh 把这段 Java/Python/C++ 逻辑改写成 ArkTS，不要出现 ArkTSCheck 错误。
```

### 方式二：让 Codex 自动触发

当任务包含这些关键词时，Skill 适合自动触发：

- ArkTS、ETS、HarmonyOS NEXT、纯血鸿蒙；
- ArkUI 页面、`.ets` 组件、状态管理；
- ArkTSCheck、ArkTS 错误码、TypeScript 到 ArkTS 迁移；
- Python/C/C++/Java 代码改 ArkTS。

### 方式三：修复已有编译日志

把完整报错贴给 Codex，并要求：

```text
使用 $arkts-ai-guard-zh 根据错误码和规则名定位原因，修复代码后再按 self-review 清单检查一次。
```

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

也可以从 GitHub 克隆后安装：

```bash
git clone https://github.com/suoniuge/arkts-ai-guard-zh.git
cp -R arkts-ai-guard-zh ~/.codex/skills/arkts-ai-guard-zh
```

## 校验

```bash
./scripts/validate-skill.sh
```

## 来源

主要依据华为开发者联盟 ArkTS 官方页面和“从 TypeScript 到 ArkTS 的适配规则”。本仓库保留规则名和错误码，但解释、修复建议和跨语言迁移说明是面向 AI 编程场景重新总结的内容。
