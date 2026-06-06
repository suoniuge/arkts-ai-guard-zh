# ArkTS AI Guard 中文版

<p align="center">
  <a href="https://github.com/suoniuge/arkts-ai-guard-zh/actions/workflows/validate.yml"><img alt="Skill validation" src="https://github.com/suoniuge/arkts-ai-guard-zh/actions/workflows/validate.yml/badge.svg"></a>
  <img alt="Codex Skill" src="https://img.shields.io/badge/Codex-Skill-111827">
  <img alt="ArkTS" src="https://img.shields.io/badge/ArkTS-AI%20Guard-ef4444">
  <img alt="Language" src="https://img.shields.io/badge/Language-%E4%B8%AD%E6%96%87-0f766e">
  <a href="./LICENSE"><img alt="License" src="https://img.shields.io/badge/License-MIT-blue"></a>
</p>

面向 Codex 的 ArkTS/ETS 防错 Skill，帮助 AI 在编写纯血鸿蒙代码时减少语法错误、类型错误和 ArkTSCheck 规则违规。

这个项目的目标很直接：让 AI 不只是“知道 ArkTS 是什么”，而是在真正生成 `.ets` / `.ts` 代码时，能提前发现自己容易写错的 ArkTS 语法，并在遇到错误码后自己定位、解释和修复。

作者/维护者：`suoniuge`（个人开发者）

## 快速开始

```bash
git clone https://github.com/suoniuge/arkts-ai-guard-zh.git
mkdir -p ~/.codex/skills
cp -R arkts-ai-guard-zh ~/.codex/skills/arkts-ai-guard-zh
```

安装后重启 Codex，然后这样使用：

```text
使用 $arkts-ai-guard-zh 帮我写一个 HarmonyOS NEXT ArkTS 页面，输出前先做 self-review。
```

如果你已经有 `.ets` / `.ts` 文件，也可以直接跑快速扫描：

```bash
python3 ~/.codex/skills/arkts-ai-guard-zh/scripts/arkts_guard_check.py EntryAbility.ets
```

## 项目亮点

- 面向 AI 编程防错，而不是普通 ArkTS 教程。
- 内置 ArkTS 官方适配规则压缩表，包含规则名、错误码、原因和修复方向。
- 内置 `arkts_guard_check.py`，可以快速扫描 `.ets/.ts` 文件里的高频 AI 错误。
- 专门处理 AI 常犯问题：动态对象、`any`、解构、JSX、DOM、原型、`delete`、`in`、`for...in` 等。
- 支持从 Python、C、C++、Java、JavaScript/TypeScript 心智迁移到 ArkTS。
- 输出 ArkTS/ETS 前要求 AI 做自检，减少“看起来像 TypeScript，但 ArkTS 编不过”的代码。
- 适合生成纯血鸿蒙 ArkUI 页面、组件、状态模型、数据模型、工具函数和报错修复方案。

## 工作原理

这个仓库把 ArkTS 防错分成三层：

1. `SKILL.md`：告诉 Codex 什么时候触发、怎么写 ArkTS、怎么修复报错。
2. `references/`：保存错误码目录、跨语言差异、自检清单，避免一次性塞进上下文。
3. `scripts/arkts_guard_check.py`：对本地 `.ets/.ts` 文件做高频错误扫描，作为输出前或提交前的第一道防线。

它不是完整编译器，也不会假装替代 DevEco Studio。它的价值是把 AI 最容易犯的 ArkTS 迁移错误提前拦下来。

## 这个 Skill 解决什么问题

AI 经常会把 Python、C、C++、Java、JavaScript 或宽松 TypeScript 的习惯带进 ArkTS，例如：

- 使用 `any`、`unknown`、`var`；
- 运行时给对象加字段或删除字段；
- 使用 `delete`、`in`、`for...in`、`prototype`、`Symbol()`；
- 写 JSX、DOM 或 React/Vue 风格 UI；
- 忘记给对象字面量、数组、函数返回值、组件状态补类型；
- 遇到 ArkTS 错误码后只猜测，不会按规则名定位原因。

这个 Skill 把华为官方 ArkTS 适配规则压缩成 AI 可执行的防错清单、错误目录和修复流程。

## 适合的任务

- 写 HarmonyOS NEXT / 纯血鸿蒙 ArkTS 页面。
- 写 ArkUI `@Entry`、`@Component`、`struct`、`build()` 组件。
- 修复 ArkTSCheck 报错和 ArkTS 编译错误。
- 根据错误码，例如 `10605005`、`10605008`、`10605038`，解释原因并改代码。
- 把 TypeScript 代码迁移到 ArkTS。
- 把 Python、C、C++、Java 的算法或业务逻辑改写成 ArkTS。
- 让 AI 在输出代码前检查是否误用了 JavaScript/TypeScript 动态特性。

## 适合什么模型

### 推荐能力画像

最适合搭配具备这些能力的模型：

- 强代码能力：能理解 TypeScript、ArkTS、类、接口、泛型、模块、异步和 UI 组件结构。
- 长上下文能力：能阅读完整错误日志、多个 `.ets` 文件和引用文档。
- 推理能力：能从错误码、规则名和代码上下文定位根因，而不是只做字符串替换。
- 指令遵循能力：能严格执行 `self-review` 清单，先修正再输出。

### OpenAI / 国际模型

优先选择各平台当前的“代码、推理、Agent、长上下文”模型，而不是只看聊天能力。

- OpenAI：优先考虑 `GPT-5.2-Codex`、`GPT-5.2`、`GPT-5.2 pro`、`GPT-5 mini`、`gpt-oss-120b` 等适合代码、推理或 Agent 任务的模型；如果官方模型页已有更新，以最新官方模型页为准。
- Claude：优先选择代码能力和长上下文更强的旗舰/推理版本，适合跨文件审查、重构和解释复杂错误日志。
- Gemini：优先选择长上下文、代码和多模态能力较强的 Pro/Thinking/Code 相关版本，适合读长项目和结合截图/报错分析。
- 本地开源模型：优先选择代码专用、推理增强、长上下文版本；小模型更适合做规则扫描和简单修复，不建议独立承担复杂 ArkUI 页面生成。

核心要求不是模型品牌，而是它能稳定遵守 Skill 的自检流程，并愿意先修正 ArkTS 规则违规再输出最终代码。

### 国产/中文大模型

推荐优先选择各平台的“代码模型、推理模型、长上下文旗舰模型”，不要只选普通聊天模型。

| 模型家族 | 推荐选择 | 适合场景 |
|---|---|---|
| 通义千问 / Qwen | Qwen Coder、Qwen3-Coder、Qwen Max、Qwen Thinking、Qwen Code 相关版本 | ArkTS 代码生成、工具调用、长上下文项目修复 |
| DeepSeek | DeepSeek Coder、DeepSeek V 系列、DeepSeek R / Reasoner 系列 | 错误分析、规则解释、低成本批量检查、代码重构 |
| Kimi / Moonshot | Kimi K 系列、Thinking、长上下文 API 版本 | 长日志、长文档、多文件 HarmonyOS 项目阅读 |
| 智谱 GLM / Z.ai | GLM 代码、推理、Agent 能力较强的版本 | 结构化修复、工具链协作、中文代码解释 |
| 豆包 / Doubao / Seed | Doubao-Seed-Code、Seed 2.0 Code、Pro/Thinking 相关版本 | 中文任务理解、Agentic Coding、ArkUI 业务页面生成 |
| 腾讯混元 / Hunyuan | Hunyuan/Hy 代码、推理、Agent、长上下文版本 | 工程化修复、工具调用、中文企业项目说明 |
| 文心 / ERNIE | ERNIE 旗舰、X 系列、Thinking/Reasoning、千帆模型列表中的较新版本 | 中文解释、企业规范、文档化修复说明 |
| MiniMax | MiniMax M 系列、Code/Agent/长上下文版本 | 长上下文代码理解、Agentic 编程、批量文件处理 |
| 百川、零一万物等 | 最新代码/推理/长上下文版本 | 作为替代或补充模型，适合规则审查和中文解释 |

选择国产模型时，建议先做一个小测试：给它一段故意包含 `var`、`any`、`delete`、JSX、对象动态加字段的 ArkTS 代码，看它能不能按本 Skill 的规则逐项改掉。如果模型会继续输出 React/DOM 或宽松 TypeScript 写法，就不适合独立生成纯血鸿蒙代码。

### 不太适合的模型

- 只能写短文本、不能稳定读代码的聊天模型。
- 上下文太短，无法同时读取 `SKILL.md` 和错误目录的模型。
- 经常忽略系统指令、自检清单或输出 JSX/DOM 写法的模型。
- 对 TypeScript 静态类型、类、接口、泛型支持很弱的模型。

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

### 方式四：命令行扫描 ArkTS 文件

```bash
python3 scripts/arkts_guard_check.py path/to/file.ets
```

扫描目录：

```bash
python3 scripts/arkts_guard_check.py entry/src/main/ets
```

输出 JSON：

```bash
python3 scripts/arkts_guard_check.py entry/src/main/ets --format json
```

脚本会检查这些高频问题：

- `var`、`any`、`unknown`；
- `delete`、`in`、`for...in`、`with`；
- `require()`、`export =`、JSX；
- `obj['field']`、解构、函数表达式、生成器；
- `prototype`、`Symbol()`、`Function.apply/call/bind`；
- 对象字面量缺少上下文类型、索引签名、DOM/React/Vue 心智误用。

扫描结果命中 `error` 时，建议先修复再继续生成或提交代码。

## 推荐 Prompt

生成页面：

```text
使用 $arkts-ai-guard-zh 帮我写一个 HarmonyOS NEXT ArkTS 页面。
要求：
1. 使用 ArkUI 声明式 UI；
2. 不要出现 any、unknown、var、delete、in、for...in、JSX；
3. 输出前根据 self-review 清单自检；
4. 如果有不确定的 HarmonyOS API，明确标注假设。
```

修复报错：

```text
使用 $arkts-ai-guard-zh 修复下面的 ArkTS 编译错误。
请先根据错误码或规则名查 error-catalog，再说明：
1. 触发了哪条 ArkTS 规则；
2. 错误原因是什么；
3. 怎么改；
4. 给出修正后的完整代码。
```

语言迁移：

```text
使用 $arkts-ai-guard-zh 把下面的 Java/Python/C++ 逻辑改写成 ArkTS。
不要机械翻译，要按 ArkTS 静态类型、固定对象布局、ArkUI/鸿蒙生态习惯重构。
```

## 典型修复方向

| 错误习惯 | ArkTS 安全写法 |
|---|---|
| `var` | `let` 或 `const` |
| `any` / `unknown` | 明确 `class`、`interface`、联合类型或泛型 |
| 动态对象加字段 | 先定义固定字段，或使用 `Map` |
| `delete obj.x` | 可选字段、`null` / `undefined`、状态枚举或 `Map.delete()` |
| `obj['field']` | `obj.field`；动态键用 `Map` |
| 解构参数 | 传入具名对象，函数体内逐字段访问 |
| 函数表达式 | 带类型的箭头函数 |
| JSX/HTML/DOM | ArkUI `struct` + `build()` + 组件链式调用 |
| `throw 'error'` | `throw new Error('error')` |
| `require` / `export =` | 标准 ES module `import` / `export` |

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
    ├── arkts_guard_check.py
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

校验内容包括：

- `SKILL.md` frontmatter 是否有效；
- 必备引用文件和 Agent 元数据是否存在；
- `arkts_guard_check.py` 能否正常扫描安全示例；
- `arkts_guard_check.py` 能否拦截故意写错的 ArkTS 示例。

## 适用边界

这个 Skill 能显著减少 ArkTS 语法和迁移类错误，但它不是 HarmonyOS SDK 的离线完整镜像。对于具体系统 API、权限声明、设备能力、API level 差异，仍建议结合 DevEco Studio、官方文档和真实编译结果验证。

## 来源

主要依据华为开发者联盟 ArkTS 官方页面和“从 TypeScript 到 ArkTS 的适配规则”。本仓库保留规则名和错误码，但解释、修复建议和跨语言迁移说明是面向 AI 编程场景重新总结的内容。

模型推荐部分按“能力画像 + 模型家族”表达，避免绑定过时的单一版本。具体生产使用时，请选择各平台最新的代码、推理或长上下文版本。来源和边界说明见 [`docs/sources.md`](./docs/sources.md)。
