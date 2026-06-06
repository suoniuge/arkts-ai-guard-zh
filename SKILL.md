---
name: arkts-ai-guard-zh
description: Use this skill when writing, reviewing, translating, or debugging ArkTS or ETS code for HarmonyOS NEXT, especially to prevent ArkTS compile errors, fix ArkTSCheck rule violations, migrate TypeScript or habits from Python, C, C++, or Java into ArkTS, or explain ArkTS syntax differences in Chinese.
---

# ArkTS AI Guard 中文版

## 目标

这个 Skill 用来帮助 AI 写出更像 ArkTS、也更容易通过编译的纯血鸿蒙代码。重点不是讲语言历史，而是减少 AI 把 Python、C、C++、Java、JavaScript 或宽松 TypeScript 的习惯误带进 ArkTS。

## 使用原则

写 ArkTS/ETS 代码前，先把它当作“静态类型、固定对象布局、面向 HarmonyOS/ArkUI 的 TypeScript 子集和扩展”来处理。

必须优先做到：

- 用 `let` 或 `const`，不要用 `var`。
- 给对象字面量、数组、函数返回值、组件状态、回调参数补明确类型。
- 不用 `any`、`unknown`、`Object`、`object` 当作偷懒类型；改成 `class`、`interface`、联合类型、泛型或 `Map`。
- 不在运行时给对象加属性、删属性、改方法，避免 `delete`、`in`、`obj['field']`、`Symbol()`、`prototype`。
- 不使用解构赋值、参数解构、函数表达式、生成器、`Function.apply/call/bind`、`require`、`export =`、JSX。
- 把所有静态 `import` 放在文件最前面。
- `throw` 只抛 `Error` 或其子类。
- 在 `.ets` 里按 ArkUI 声明式组件写法组织 UI，不使用 DOM、React JSX、浏览器事件模型或 Web 组件心智模型。

## 工作流

1. 判断目标文件类型：页面或组件 `.ets`、业务逻辑 `.ets/.ts`、NAPI/C++ 桥接、迁移代码、还是编译错误修复。
2. 如果用户给了错误码、规则名或日志，先读 `references/error-catalog.zh-CN.md`，用规则名或错误码定位原因。
3. 如果用户要从 Python/C/C++/Java 思路转 ArkTS，读 `references/language-comparison.zh-CN.md`，先纠正语言心智模型再写代码。
4. 写代码后，必须按 `references/self-review.zh-CN.md` 自检一次；如果发现违规，先修正再输出。
5. 如果目标代码已经落在本地 `.ets/.ts` 文件中，优先运行快速扫描脚本：

```bash
python3 scripts/arkts_guard_check.py path/to/file.ets
```

6. 扫描脚本报出的每个 `error` 都要先修复；`warning` 要判断是否确实违反 ArkTS 静态类型或 ArkUI 心智。
7. 输出修复时说明：触发的 ArkTS 规则、错误原因、改法、改后的代码片段。

快速扫描脚本只覆盖 AI 高频错误模式，不能替代 DevEco Studio、ArkTSCheck 或真实 HarmonyOS SDK 编译。遇到具体系统 API、权限、设备能力或 API level 问题时，要明确标注未验证部分。

## 常用修复模板

动态对象改静态模型：

```ts
interface UserProfile {
  id: number;
  name: string;
  nickname?: string;
}

let user: UserProfile = { id: 1, name: 'Ada' };
user.nickname = 'coder';
```

字典/动态键改 `Map`：

```ts
let scores: Map<string, number> = new Map<string, number>();
scores.set('math', 96);
let mathScore: number | undefined = scores.get('math');
```

空值改联合类型：

```ts
let title: string | null = null;
title = 'Home';
```

函数表达式改箭头函数，并补类型：

```ts
let formatName: (name: string) => string = (name: string): string => {
  return name.trim();
};
```

对象字面量先声明类型：

```ts
class Point {
  x: number = 0;
  y: number = 0;
}

let point: Point = { x: 1, y: 2 };
```

## ArkUI 生成约束

生成 ArkUI 页面或组件时：

- 页面入口使用 `@Entry` 和 `@Component`，组件主体使用 `struct`。
- 状态字段用合适装饰器，如 `@State`；状态字段要初始化。
- UI 树写在 `build()` 中，使用 `Column() { ... }`、`Row() { ... }`、`Text()`、`Button()` 等声明式组件。
- 事件回调用箭头函数，避免函数表达式和裸 `this`。
- 不输出 JSX、HTML、DOM API、CSS 文件写法或 React/Vue 生命周期。

## 参考文件

- `references/error-catalog.zh-CN.md`：ArkTS 官方适配规则压缩版，包含规则名、错误码、原因和修复方向。
- `references/language-comparison.zh-CN.md`：ArkTS 与 Python、C、C++、Java 的关键差异和迁移心智模型。
- `references/self-review.zh-CN.md`：AI 输出 ArkTS 前后的自检清单。
- `scripts/arkts_guard_check.py`：本地 ArkTS/ETS 高频错误扫描脚本，用于输出前或提交前做快速防错。
