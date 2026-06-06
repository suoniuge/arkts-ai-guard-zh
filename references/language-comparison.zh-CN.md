# ArkTS 与 Python、C、C++、Java 的差异心智模型

用途：当用户要求“用某语言思路写 ArkTS”或 AI 正在把其他语言习惯带入 ArkTS 时，先读本文件。

## 一句话定位

ArkTS 最接近“带有 HarmonyOS/ArkUI 约束的 TypeScript 静态子集”，不是 Python 脚本语言，也不是 C/C++ 的系统语言，更不是 Java 的 JVM 语言。它支持类、接口、模块、泛型、异步和声明式 UI，但强烈限制动态对象、动态类型、原型、运行时反射和宽松类型转换。

## 与 Python

相同点：

- 都适合快速表达业务逻辑。
- 都有高级集合、字符串、异步/并发相关能力。
- 都能用对象封装数据和行为。

关键差异：

- Python 是运行时动态类型；ArkTS 要在编译期尽量确定类型。
- Python `dict` 可以随时加键；ArkTS 对象布局固定，动态键应使用 `Map`。
- Python 习惯 `None`；ArkTS 要显式写 `T | null` 或 `T | undefined`。
- Python 可以猴子补丁；ArkTS 不支持 prototype/方法运行时替换。
- Python 解构很自然；ArkTS 限制解构赋值和参数解构。

AI 防错规则：

- 不要把 Python 字典直译为无类型对象字面量。
- 不要输出“先创建空对象再逐步加字段”的代码。
- 不要用 Python 式真值判断替代显式类型和空值判断。

## 与 C

相同点：

- 都重视明确的数据结构和函数边界。
- 都不鼓励随意改变对象布局。

关键差异：

- C 是过程式、手动内存管理；ArkTS 是托管运行时和面向对象/声明式 UI。
- C 的 `struct` 是数据布局概念；ArkTS/ArkUI 的 `struct` 是组件声明形式，不能按 C 结构体心智使用。
- C 有指针、宏、头文件；ArkTS 没有这些语法。
- C 错误常靠返回码；ArkTS 代码里异常要抛 `Error` 实例。

AI 防错规则：

- 不要生成指针、地址、`malloc/free`、宏或头文件风格。
- 不要把 ArkUI `struct` 写成 C struct 字段表。
- 与 C/C++ 互操作应放在 NAPI/Native 层，ArkTS 侧保持类型化 API。

## 与 C++

相同点：

- 都有类、访问修饰符、构造函数和一定的泛型/模板式抽象能力。
- 都适合把复杂业务建模为类型。

关键差异：

- C++ 支持多范式、模板元编程、运算符重载、手动资源管理；ArkTS 不支持这些写法。
- C++ 的继承、多态、RAII 不能机械照搬到 ArkTS。
- ArkTS 的泛型更像静态类型辅助，不是 C++ 模板展开。
- ArkTS 限制 `instanceof`、类型转换和动态运行时能力。

AI 防错规则：

- 不要生成析构函数、引用/指针、模板特化、运算符重载、宏。
- 不要用 C++ 多继承心智；ArkTS 更偏接口、单继承和组合。
- 资源释放用框架生命周期、显式方法或 Promise 流程表达。

## 与 Java

相同点：

- 都偏静态类型，有类、接口、访问控制、异常和模块化组织。
- Java 开发者的“先建类型再实例化”习惯对 ArkTS 有帮助。

关键差异：

- ArkTS 语法来自 TypeScript，不是 Java；变量声明、函数类型、泛型、模块导入都不同。
- Java 的运行时反射、注解生态、线程模型不能直接搬到 ArkTS。
- ArkTS UI 使用 ArkUI 声明式组件，不是 Android XML/View 或 Java Swing。
- ArkTS 不支持接口继承类、声明合并、结构化类型、部分构造签名等 TS/Java 混合想象。

AI 防错规则：

- 不要输出 Java 包声明、`public class Main`、`new Thread()`、Java 集合 API。
- 可以借鉴 Java 的类型建模，但 ArkTS 代码要用 `let`、`interface`、`class`、`import` 和 ArkUI 组件语法。
- 异步和并发按 HarmonyOS 能力选 TaskPool、Worker、Promise 或 async/await，不套 Java Thread 模型。

## 与 TypeScript/JavaScript

相同点：

- ArkTS 保留大量 TypeScript 基本语法和风格。
- 支持类、接口、泛型、模块、箭头函数和 Promise/async 写法。

关键差异：

- ArkTS 通过规范强化静态检查，很多 TS 能跑的动态写法在 ArkTS 会报错。
- 不支持或限制 `any/unknown`、动态对象布局、结构化类型、原型、`delete`、`in`、`for...in`、JSX、UMD、`require`。
- 对象字面量通常需要上下文类型。

AI 防错规则：

- “TS 能写”不等于 “ArkTS 能编译”。
- 先查 `error-catalog.zh-CN.md`，再把动态 TS 写法重构为静态 ArkTS。

## 正确迁移思路

从其他语言转 ArkTS 时，按这个顺序设计：

1. 数据形状：先定义 `interface` 或 `class`。
2. 状态：用明确字段、联合类型和初始化值表达。
3. 集合：固定结构用数组，动态键用 `Map`。
4. 行为：用方法或带类型的箭头函数。
5. UI：用 ArkUI `struct`、`build()`、装饰器和声明式组件。
6. 并发：用 HarmonyOS 推荐的 TaskPool、Worker、Promise 或 async/await，不搬线程/指针/猴子补丁模型。

