# Sources

Checked on 2026-06-06.

## Huawei Developer Sources

- Huawei Developer ArkTS Chinese overview: https://developer.huawei.com/consumer/cn/arkts/
- Huawei Developer ArkTS getting started: https://developer.huawei.com/consumer/cn/arkts/devstart/
- Huawei Developer ArkTS English overview: https://developer.huawei.com/consumer/en/arkts/
- Huawei Developer TypeScript-to-ArkTS adaptation rules: https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/typescript-to-arkts-migration-guide

## Model Capability Sources

The README model section is intentionally expressed as model-family guidance rather than a fixed ranking. Checked source pages include:

- OpenAI model list and latest model guidance: https://platform.openai.com/docs/models
- Qwen official model resources and coding notes: https://github.com/QwenLM and https://qwenlm.github.io/blog/qwen3-coder/
- Alibaba Cloud Model Studio model list: https://www.alibabacloud.com/help/en/model-studio/user-guide/model/
- DeepSeek official site and reasoning model docs: https://www.deepseek.com/en and https://api-docs.deepseek.com/guides/reasoning_model
- Kimi help center and API model list: https://www.kimi.com/help/getting-started/overview and https://platform.kimi.ai/docs/models
- Zhipu / GLM official site: https://www.zhipuai.cn/en/
- Volcengine Doubao product page: https://www.volcengine.com/product/doubao
- Tencent Hunyuan / Hy announcement: https://www.tencent.com/en-us/articles/2202320.html
- Baidu ERNIE / Qianfan model resources: https://cloud.baidu.com/product/model.html and https://cloud.baidu.com/doc/qianfan/s/rmh4stp0j
- MiniMax model resources: https://www.minimax.io/models/text/m3 and https://www.minimax.io/

## Extracted Official Facts Used

- ArkTS is HarmonyOS's application development language and is based on TypeScript syntax and ecosystem.
- ArkTS strengthens static checking and type inference rules to improve robustness, stability, and runtime performance.
- ArkTS supports declarative UI with ArkUI, state management, rendering control, TaskPool, Worker, Sendable, standard libraries, and modular development.
- ArkTS restricts TypeScript features that reduce correctness or add runtime overhead.
- Huawei's adaptation-rule document exposes ArkTS rule names and error codes such as `arkts-no-var` / `10605005`, `arkts-no-any-unknown` / `10605008`, and `arkts-no-untyped-obj-literals` / `10605038`.

## Interpretation Boundary

The skill's error catalog preserves official rule names and error codes, but the root-cause notes, AI guardrails, and cross-language migration advice are original summaries intended to help AI produce safer ArkTS code.

The model section is not a benchmark claim. It recommends capability profiles that are useful for this skill: coding strength, reasoning, long context, tool use, and instruction following.
