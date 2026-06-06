# ArkTS 易错规则目录 中文版

用途：当生成、审查或修复 ArkTS/ETS 代码时，用本目录把错误码、规则名或错误现象映射到根因和修复方向。规则名与错误码来自华为开发者联盟“从 TypeScript 到 ArkTS 的适配规则”，说明和修复策略为本 Skill 的压缩总结。

## 处理顺序

1. 先定位错误码或规则名，例如 `10605005` 或 `arkts-no-var`。
2. 没有错误码时，按现象分类查找：对象/类型、函数/类、模块、运算符、ArkUI 写法。
3. 修复时优先让代码更静态、更显式、更接近类/接口模型。
4. 修完后再做一次全文件检查，避免修一个错误引入另一个 ArkTS 限制。

## 对象、类型和静态布局

| 规则 | 级别 | 错误码 | 常见原因 | 修复方向 |
|---|---:|---:|---|---|
| `arkts-identifiers-as-prop-names` | 错误 | 10605001 | 对象属性名使用数字、普通字符串或不适合作字段的动态键。 | 改成合法标识符字段；动态键使用 `Map<K,V>`；数组元素用数值索引。 |
| `arkts-no-symbol` | 错误 | 10605002 | 用 `Symbol()` 给对象制造动态属性。 | 不用符号属性；需要迭代时只保留 `Symbol.iterator` 场景。 |
| `arkts-unique-names` | 错误 | 10605004 | 类、接口、枚举、命名空间、变量或函数重名。 | 给类型和值使用不同命名，避免 TS 式声明合并心智。 |
| `arkts-no-var` | 错误 | 10605005 | 使用 `var`。 | 改为块级作用域的 `let` 或不可变的 `const`。 |
| `arkts-no-any-unknown` | 错误 | 10605008 | 用 `any` 或 `unknown` 逃避类型设计。 | 建 `interface/class`、联合类型、泛型约束、`Record` 或 `Map`。 |
| `arkts-no-untyped-obj-literals` | 错误 | 10605038 | 对象字面量没有上下文类型。 | 先声明 `interface` 或 `class`，再写 `let item: Item = { ... }`。 |
| `arkts-no-noninferrable-arr-literals` | 错误 | 10605043 | 数组元素类型混乱或无法推断。 | 显式写 `Array<T>` / `T[]`，保证元素类型可推断；异构结构改类或联合类型。 |
| `arkts-no-definite-assignment` | 警告 | 10605134 | 使用 `let v!: T` 或类字段确定赋值断言。 | 声明时初始化，或用 `T | null` 并在使用前判空。 |
| `arkts-strict-typing-required` | 错误 | 10605146 | 用 `@ts-ignore`、`@ts-nocheck` 关闭类型检查。 | 删除忽略注释，修正真实类型问题。 |
| `arkts-no-props-by-index` | 错误 | 10605029 | 用 `obj['field']` 动态访问字段。 | 改 `obj.field`；确实需要动态键时用 `Map`。 |
| `arkts-no-delete` | 错误 | 10605059 | 用 `delete obj.field`。 | 字段保留但设为 `undefined`/`null`，或用可选属性、状态枚举、`Map.delete()`。 |

## 函数、类和面向对象

| 规则 | 级别 | 错误码 | 常见原因 | 修复方向 |
|---|---:|---:|---|---|
| `arkts-no-func-expressions` | 错误 | 10605046 | 写 `let f = function (...) {}`。 | 改成带类型的箭头函数。 |
| `arkts-no-implicit-return-types` | 错误 | 10605090 | 返回值依赖另一个未显式标注的函数调用。 | 给函数、方法、回调补返回类型。 |
| `arkts-no-destruct-params` | 错误 | 10605091 | 函数参数使用对象或数组解构。 | 传入具名参数对象，再在函数体内用点访问字段。 |
| `arkts-no-nested-funcs` | 错误 | 10605092 | 在函数体内声明普通函数。 | 提升到外层，或改为局部箭头函数。 |
| `arkts-no-standalone-this` | 错误 | 10605093 | 在普通函数或静态方法中用 `this`。 | 只在类实例方法中使用 `this`；静态方法改用类名或显式参数。 |
| `arkts-no-generators` | 错误 | 10605094 | 使用 `function*` 或 `yield`。 | 改成数组、迭代器类、`async/await` 或显式状态机。 |
| `arkts-no-func-props` | 错误 | 10605139 | 给函数对象挂属性。 | 定义类，把函数行为和状态放到字段/方法中。 |
| `arkts-no-func-apply-call` | 错误 | 10605152 | 用 `Function.apply` 或 `Function.call` 改变调用上下文。 | 直接调用函数；需要上下文时改类实例方法。 |
| `arkts-no-func-bind` | 警告 | 10605140 | 用 `Function.bind` 固定 `this`。 | 改箭头函数或显式闭包参数。 |
| `arkts-no-private-identifiers` | 错误 | 10605003 | 使用 `#privateField`。 | 改 `private fieldName: T`。 |
| `arkts-no-multiple-static-blocks` | 错误 | 10605016 | 一个类有多个 `static {}`。 | 合并为一个静态块。 |
| `arkts-no-ctor-prop-decls` | 错误 | 10605025 | 在构造函数参数里声明字段。 | 在 class 作用域声明字段，在 constructor 中赋值。 |
| `arkts-no-class-literals` | 错误 | 10605050 | 使用 class 表达式。 | 改为具名 class 声明。 |
| `arkts-implements-only-iface` | 错误 | 10605051 | `implements` 后接 class。 | 只 implements 接口；继承 class 用 `extends`。 |
| `arkts-no-method-reassignment` | 错误 | 10605052 | 运行时替换对象方法。 | 用继承、多态、策略类或函数参数。 |
| `arkts-no-classes-as-obj` | 警告 | 10605149 | 把 class 当普通对象赋值或传递。 | 明确传实例、工厂函数或类型参数。 |
| `arkts-no-call-signatures` | 错误 | 10605014 | 对象类型里写 call signature。 | 改 class 方法或箭头函数类型。 |
| `arkts-no-ctor-signatures-type` | 错误 | 10605015 | 对象类型里写构造签名。 | 改用具体 class 或工厂函数。 |
| `arkts-no-ctor-signatures-funcs` | 错误 | 10605106 | 使用构造函数类型。 | 用 class、工厂函数或 lambda 类型。 |
| `arkts-no-prototype-assignment` | 错误 | 10605136 | 给 `prototype` 赋值或扩展方法。 | 把方法直接声明在 class 中。 |

## 类型系统、类型保护和泛型

| 规则 | 级别 | 错误码 | 常见原因 | 修复方向 |
|---|---:|---:|---|---|
| `arkts-no-indexed-signatures` | 错误 | 10605017 | 使用 `[key: string]: T` 索引签名。 | 改 `Map<string,T>`、数组或显式字段。 |
| `arkts-no-obj-literals-as-types` | 错误 | 10605040 | 用 `{ a: number }` 直接声明类型。 | 改 `interface` 或 `class`。 |
| `arkts-no-inferred-generic-params` | 错误 | 10605034 | 只靠返回值推断泛型。 | 显式写泛型实参，如 `foo<string>()`。 |
| `arkts-no-intersection-types` | 错误 | 10605019 | 使用 `A & B`。 | 用接口继承或类组合。 |
| `arkts-no-typing-with-this` | 错误 | 10605021 | 使用 `this` 类型。 | 改具体类名或接口名。 |
| `arkts-no-conditional-types` | 错误 | 10605022 | 使用条件类型或 `infer`。 | 改显式类型层级、重载设计或普通泛型约束。 |
| `arkts-no-aliases-by-index` | 错误 | 10605028 | 使用索引访问类型，如 `T['x']`。 | 抽出命名类型。 |
| `arkts-no-structural-typing` | 错误 | 10605030 | 依赖“字段长得一样就兼容”。 | 用名义类型思路：接口实现、继承或显式转换。 |
| `arkts-no-mapped-types` | 错误 | 10605083 | 使用映射类型。 | 手写接口或使用有限的工具类型。 |
| `arkts-no-is` | 错误 | 10605096 | 使用 TypeScript 的 `x is T` 谓词。 | 用 `instanceof` 和 `as` 组合做类型保护。 |
| `arkts-no-utility-types` | 错误 | 10605138 | 使用不支持的 TS Utility Types。 | 只用受支持的 `Partial`、`Required`、`Readonly`、`Record`，或手写类型。 |
| `arkts-no-as-const` | 错误 | 10605142 | 使用 `as const` 或字面量类型心智。 | 改 enum、readonly 字段、常量对象或明确类型。 |
| `arkts-as-casts` | 错误 | 10605053 | 用 `<T>x` 转型，或做不安全转型。 | 只用 `x as T`；转引用类型前校验，基础类型转包装对象用 `new`。 |
| `arkts-no-types-in-catch` | 错误 | 10605079 | `catch (e: unknown)` 或 `catch (e: any)`。 | 省略 catch 参数类型，并在内部做安全判断。 |

## 语句、运算符和运行时特性

| 规则 | 级别 | 错误码 | 常见原因 | 修复方向 |
|---|---:|---:|---|---|
| `arkts-no-destruct-assignment` | 错误 | 10605069 | 使用数组或对象解构赋值。 | 用临时变量和点访问。 |
| `arkts-no-destruct-decls` | 错误 | 10605074 | 声明时解构变量。 | 先声明对象，再逐字段赋值。 |
| `arkts-no-for-in` | 错误 | 10605080 | 用 `for ... in` 枚举对象属性。 | 数组用 `for`/`for...of`；键值集合用 `Map`。 |
| `arkts-no-with` | 错误 | 10605084 | 使用 `with`。 | 显式写对象名或局部变量。 |
| `arkts-limited-throw` | 错误 | 10605087 | 抛出 string、number 或普通对象。 | `throw new Error(message)`，或定义 Error 子类。 |
| `arkts-no-comma-outside-loops` | 错误 | 10605071 | 在普通表达式里用逗号运算符。 | 拆成多条语句；逗号只用于 `for` 循环控制区。 |
| `arkts-no-polymorphic-unops` | 错误 | 10605055 | 对字符串或非数值使用一元 `+`、`-`、`~`。 | 先显式转换成 `number`。 |
| `arkts-no-type-query` | 错误 | 10605060 | 把 `typeof` 用作类型查询。 | `typeof` 只用于表达式；类型改成显式声明。 |
| `arkts-instanceof-ref-types` | 错误 | 10605065 | 对基础类型使用 `instanceof`。 | `instanceof` 左侧必须是引用类型实例；基础类型用 `typeof` 表达式检查。 |
| `arkts-no-in` | 错误 | 10605066 | 用 `in` 检查属性存在。 | 用类型设计保证字段存在；需要多态时用 `instanceof`。 |
| `arkts-no-spread` | 错误 | 10605099 | 对普通对象展开。 | 展开只用于数组、Array 子类、TypedArray 的有限场景；对象合并手写字段赋值。 |

## 模块、命名空间、接口、枚举和标准库

| 规则 | 级别 | 错误码 | 常见原因 | 修复方向 |
|---|---:|---:|---|---|
| `arkts-no-require` | 错误 | 10605121 | 使用 `require()` 或 import 赋值表达式。 | 改标准 `import`。 |
| `arkts-no-export-assignment` | 错误 | 10605126 | 使用 `export = ...`。 | 改命名导出或默认导出。 |
| `arkts-no-ambient-decls` | 错误 | 10605128 | 写 ambient module 声明。 | 使用 ArkTS 与 JS 互操作机制或真实模块声明。 |
| `arkts-no-module-wildcards` | 错误 | 10605129 | 模块名使用通配符。 | 使用具体模块路径。 |
| `arkts-no-umd` | 错误 | 10605130 | 使用 UMD 模块定义。 | 改 ES module。 |
| `arkts-no-import-assertions` | 错误 | 10605143 | 使用 import assertions。 | 改普通 import。 |
| `arkts-no-ts-deps` | 错误 | 10605147 | `.ts/.js` 反向 import `.ets`。 | 允许 `.ets` import `.ets/.ts/.js`；公共逻辑放 `.ts`，UI 放 `.ets`。 |
| `arkts-no-misplaced-imports` | 错误 | 10605150 | import 前已有其他语句。 | 把静态 import 移到文件顶部。 |
| `arkts-no-ns-as-obj` | 错误 | 10605114 | 把 namespace 当运行时对象。 | 改模块或 class。 |
| `arkts-no-ns-statements` | 错误 | 10605116 | namespace 内写非声明语句。 | 移到函数或模块顶层逻辑。 |
| `arkts-no-ctor-signatures-iface` | 错误 | 10605027 | interface 内写构造签名。 | 改普通方法、工厂函数或 class。 |
| `arkts-no-extend-same-prop` | 错误 | 106050102 | 接口继承多个含同名方法但返回类型冲突的接口。 | 拆分接口，或统一方法签名。 |
| `arkts-extends-only-class` | 错误 | 10605104 | 接口继承 class。 | 接口只继承接口；class 继承 class。 |
| `arkts-no-enum-mixed-types` | 错误 | 10605111 | enum 成员初始化表达式类型混合或运行期计算。 | 使用同类型编译期常量。 |
| `arkts-no-enum-merging` | 错误 | 10605113 | 合并 enum 声明。 | 合并到一个 enum 块。 |
| `arkts-no-decl-merging` | 错误 | 10605103 | 类或接口声明合并。 | 单一定义，必要时用继承/组合。 |
| `arkts-no-globalthis` | 警告 | 10605137 | 使用 `globalThis` 或全局可变状态。 | 改模块变量、单例类或依赖注入。 |
| `arkts-no-new-target` | 错误 | 10605132 | 使用 `new.target`。 | 改显式构造参数或工厂函数。 |
| `arkts-limited-stdlib` | 错误 | 10605144 | 调用与动态特性相关的 JS/TS 标准库接口，如 `eval`、原型反射、部分 `Proxy/Reflect`。 | 换静态可分析的类、函数和集合 API。 |
| `arkts-limited-esobj` | 警告 | 10605151 | 在 `.ets` 中滥用跨 JS/TS 动态对象 `ESObject`。 | 尽快转换为具体 ArkTS 类型，限制作用域。 |
| `arkts-no-jsx` | 错误 | 10605054 | 输出 JSX/React 风格代码。 | 改 ArkUI 声明式组件语法。 |

## 高发 AI 错误速查

- 生成类似 Python dict 的对象并继续加字段：改 `interface/class` 或 `Map`。
- 把 C/C++ 的指针/宏/手动内存管理写进 ArkTS：改引用对象、类、模块常量或 NAPI 边界。
- 按 Java 写 getter/setter 过度包装：ArkTS 可用类字段、方法和接口，但仍要显式类型。
- 按 JavaScript 写动态原型、`this` 绑定、`delete`、`in`、`for...in`：改静态对象模型。
- 按 React/Vue 写 JSX、DOM、生命周期：改 ArkUI `struct` + `build()` + 装饰器状态。

