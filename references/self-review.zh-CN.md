# ArkTS 输出自检清单 中文版

在输出 ArkTS/ETS 代码前，AI 必须逐项检查。发现问题时先修代码，再给用户最终答案。

## 生成前

- 明确文件类型：`.ets` 页面/组件、普通 `.ets` 模块、`.ts` 公共逻辑、还是 Native/NAPI 边界。
- 明确目标 HarmonyOS 场景：ArkUI 页面、服务能力调用、数据模型、并发任务、组件封装或错误修复。
- 若不确定 API 包名或 HarmonyOS 版本，不要编造；说明假设并把代码集中在语法和结构正确性上。

## 语法自检

- 没有 `var`、`any`、`unknown`、`delete`、`in`、`for...in`、`with`、`require`、`export =`、JSX。
- 没有对象或参数解构；没有普通函数表达式；没有 `Function.apply/call/bind`。
- 没有对象运行时加字段、删字段、换方法、prototype 修改或 `Symbol()` 动态属性。
- 静态 `import` 在文件最前面。
- `throw` 抛的是 `new Error(...)` 或 Error 子类。
- `catch` 不标注 `any`/`unknown` 类型。

## 类型自检

- 每个对象字面量都有上下文类型。
- 数组类型可推断或显式标注。
- 函数和回调返回类型清晰，特别是返回另一个函数调用时。
- 空值使用 `T | null` 或 `T | undefined`。
- 动态键使用 `Map`，不是 `{ [key: string]: T }` 或 `obj[key]`。
- 需要类型保护时，用 `instanceof`、`as` 和显式分支，不用 `is` 谓词。

## ArkUI 自检

- 页面入口和组件使用 `@Entry`、`@Component`、`struct`、`build()`。
- 状态字段有装饰器和初始值。
- UI 使用 ArkUI 组件链式写法，不是 HTML/JSX/CSS。
- 事件处理用箭头函数，并避免裸 `this`。
- 组件属性、状态、列表数据都有明确类型。

## 工具自检

如果代码已经保存为本地 `.ets` / `.ts` 文件，先运行：

```bash
python3 scripts/arkts_guard_check.py path/to/file.ets
```

处理要求：

- 命中 `error` 时，必须先改代码再输出。
- 命中 `warning` 时，判断它是误报还是确实需要改成更静态的 ArkTS 写法。
- 脚本没有输出问题时，仍然要保留人工自检，因为它不是完整 ArkTS 编译器。

## 修复日志自检

如果用户给出编译错误，回答中应包含：

- 错误码或规则名。
- 错误根因。
- 修改策略。
- 修正后的 ArkTS/ETS 代码。
- 若还可能缺系统 API 或版本信息，明确标注未验证部分。
