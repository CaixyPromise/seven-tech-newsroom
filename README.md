# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-05。共 33 期、269 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-05 09:02 UTC+8；OpenRouter 日榜另截至 2026-12-04 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.0006 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 11.0T Token · DeepSeek V4.1 Flash 1017 | OpenRouter 2026-12-04 UTC 公开日榜 |
| 开源关注 | 189,131 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 31,472,145 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-05

**新模型发布与算力效率探索**

Qwen 与 MiniMax 发布新模型，Fujitsu 展示推理加速与私有部署方案；Mistral 和 OpenEuroLLM 的工程及多语模型进展按原始日期补充。

每日精选，第 033 期。收录范围：2026-12-04 09:00 至 2026-12-05 09:00（Asia/Singapore）；少量迟到消息明确保留原始来源日期。
实际首次整理：2026-12-05 09:05 UTC+8。
指标按实际保存的批次与采集时间查看。

## 1. Qwen 发布 Qwen4 首款开放权重模型，支持百万 Token 上下文

![百万上下文多模态开放模型。模型主体：约 35B 参数，约 3.8B 每 Token 激活；上下文：1M Token，原生长上下文窗口；输入与许可：文 / 图 / 视频，Apache 2.0 权重](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/qwen-qwen4-35b-a3b-20261204.svg)

参数与许可来自 Qwen 团队发布材料；推理支持以各工具的实际硬件条件为准。

阿里 Qwen 团队 12 月 4 日发布 Qwen4 系列首款开放权重模型 Qwen4-35B-A3B。模型可接收文本、图像和视频，原生上下文窗口为 100 万 Token，权重采用 Apache 2.0 许可。

模型主体约 350 亿参数，每个 Token 激活约 38 亿参数，另含约 205 亿参数的逐层 N-gram 嵌入。Hugging Face 表示，Transformers、llama.cpp、vLLM、SGLang 等推理工具已提供首日支持；这些支持覆盖不同硬件与部署方式，实际运行仍取决于设备资源。

分类：模型；状态：开放权重发布；原文日期：2026-12-04。

来源：[Hugging Face Blog / Qwen Team](https://huggingface.co/blog/qwen4)

## 2. MiniMax 发布 M4：2.74 万亿参数，原生支持百万上下文

![面向计算约束的多模态模型。总参数：2.74T，原生多模态模型；激活参数：66B / Token，MiniMax 公布；上下文：1M Token，API 与产品入口已列出](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/minimax-m4-20261204.svg)

模型参数来自 MiniMax；能力定位为厂商陈述，API 与产品入口以官方页面为准。

MiniMax 于 12 月 4 日公布原生多模态模型 M4，模型总参数为 2.74 万亿，每个 Token 激活 660 亿参数，并支持 100 万 Token 上下文。公司称 M4 是其迄今训练的能力最强模型，并已提供 API、M Plan 与 MiniMax Code 使用入口。

MiniMax 将 M4 定位为面向编程、金融、设计和电脑操作等任务的模型，并把训练与推理效率、异构芯片协同列为设计重点。当前发布材料以厂商说明和内部评测为主，不能据此直接推断不同用户工作负载下的实际成本或效果。

分类：模型；状态：产品与 API 发布；原文日期：2026-12-04。

来源：[MiniMax Research](https://www.minimax.io/blog/m4)

## 3. Fujitsu 推出 PHOTON 架构，称长文本推理最高提速 11.4 倍

![推理架构与私有模型编排。长文本推理：最高 11.4×，Laguna S 2.1，约 1M Token；模型编排：私有与外部协作，按企业披露策略处理数据；验证阶段：客户 PoC 启动，非普遍商业部署结果](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/fujitsu-kozuchi-photon-20261204.svg)

加速、基准与 Token 降幅均来自 Fujitsu 自测；客户概念验证刚启动。

Fujitsu 12 月 4 日公布 Kozuchi PHOTON 架构和模型转换技术，并启动客户概念验证。公司称，这项技术可将开放权重 Transformer 模型转换为分层处理结构；在约 100 万 Token 长文本条件下，Laguna S 2.1 推理吞吐量达到转换前的 11.4 倍，Inkling 2 Small 达到 9.3 倍。

Fujitsu 同时发布 Multi LLM Orchestrator，计划让企业在私有环境中处理机密数据，并仅将获准披露的必要信息交给外部模型。公司报告称，一个编程任务的外部 AI Token 使用量减少约 87%，多模型答案整合后 LiveCodeBench 得分由 90.2% 提升至 92.2%。这些结果来自 Fujitsu 的测试与概念验证，尚非普遍部署成效。

分类：基础设施；状态：技术发布与客户概念验证；原文日期：2026-12-04。

来源：[Fujitsu Global](https://global.fujitsu/en-global/pr/news/2026/12/04-02)

## 4. Ditchley 发布 Dumfries House 人工智能原则

![以人为中心的 AI 原则。发展边界：前沿审慎，谨慎评估新能力；责任：人类问责，人对技术选择负责；社会影响：公平分享，就业、教育与利益负担](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/ditchley-dumfries-house-principles-20261204.svg)

Ditchley 发布的价值框架；不构成监管制度。

Ditchley Foundation 于 12 月 4 日发布 Dumfries House 人工智能原则。文件提出，AI 应服务人类与环境，前沿发展需要审慎，并由人承担责任；同时强调 AI 对就业与教育带来的机会，以及公平分配技术收益和负担。

这些原则源于英国国王查尔斯三世 9 月在 Dumfries House 召集的讨论，参与者来自科技企业、政府、学界、公民社会和慈善组织。Ditchley 表示，这套框架意在帮助公众与机构判断技术选择，不是监管制度，也没有试图解决所有伦理问题。

分类：治理；状态：原则发布；原文日期：2026-12-04。

来源：[Ditchley Foundation](https://www.ditchley.com/news/ditchley-launches-the-dumfries-house-principles-on-ai)

## 5. Mistral 预览 Crashtral，面向车辆正面碰撞的物理基础模型

![车辆碰撞模拟的物理基础模型。训练模拟：40,000 次，覆盖 8 款车型；适配新车型：44 次模拟，对照厂商基线 108 次；当前范围：正面碰撞，开放权重计划 2027 年 1 月](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/mistral-crashtral-20261203.svg)

Mistral 研究预览仅覆盖正面碰撞；数字为厂商评估，开放权重计划于 2027 年 1 月。

Mistral 在 12 月 3 日发布 Crashtral 研究预览，这是其 Forged 系列的物理基础模型，面向车辆正面碰撞模拟。公司称，模型可在数秒内预测车身形变，并把从一个车型学到的碰撞规律迁移至其他车辆；完整碰撞仿真与实体原型仍用于工程验证。

Mistral 称，模型使用 8 款车型的 4 万次碰撞模拟训练，并以三种规模提供预览；为适配新车型，模型所需模拟次数比该公司选取的单车型预训练基线更少。当前预览只覆盖正面碰撞，合作方正在用自有数据评估，开放权重计划于 2027 年 1 月发布。

分类：研究；状态：早期研究预览；原文日期：2026-12-03。

来源：[Mistral Research](https://mistral.ai/news/mistral-crash-dynamics/)

## 6. OpenEuroLLM 发布首款模型 Prelude 9B 及训练材料

![公开训练过程的欧洲多语基础模型。模型类型：9B 文本基础模型，不是指令微调聊天助手；训练规模：约 10T Token，1,024 GPU / Leonardo；上下文：256K Token，由 4K 扩展；开放内容：权重 / 代码 / 日志，部分训练数据待整理](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openeurollm-prelude-9b-20261203.svg)

OpenEuroLLM 发布材料；公开训练数据目前仍有退火阶段待整理。

OpenEuroLLM 于 12 月 3 日发布首款官方模型 Prelude 9B。它是稠密文本基础模型，并非已经指令微调的聊天助手；联盟同步公开模型检查点、训练配置、代码、训练日志和评测材料，相关发布采用 Apache 2.0 许可。

该模型在意大利 Leonardo 超级计算机上使用 1,024 张 GPU 训练约 10 万亿 Token，数据覆盖 35 种语言。上下文从 4,000 Token 扩展至 256,000 Token；训练数据中目前可下载的部分尚不包含完整的退火阶段数据，指令微调版本仍在筹备。

分类：开源；状态：基础模型与训练材料发布；原文日期：2026-12-03。

来源：[OpenEuroLLM](https://openeurollm.eu/blog/prelude-announcement)

**历史归档**

- [2026-12-05 · 新模型发布与算力效率探索](archive/2026-12-05.md)
- [2026-12-04 · 医疗 AI 加速落地，企业智能体进入真实流程](archive/2026-12-04.md)
- [2026-12-03 · 开发智能体升级，语音评测覆盖九种语言](archive/2026-12-03.md)
- [2026-12-02 · AI 模型与基础设施集中更新，平台补充隐私和安全控制](archive/2026-12-02.md)
- [2026-12-01 · 开放模型、安全工具与算力建设出现新进展](archive/2026-12-01.md)
- [2026-11-29 · 算力租赁意向与政府网络攻击披露](archive/2026-11-29.md)
- [2026-11-27 · 模型文档能力与代理运行时更新](archive/2026-11-27.md)
- [2026-11-26 · 模型可靠性、企业代理与轨道算力的新进展](archive/2026-11-26.md)
- [2026-11-22 · 自主武器规则、AI 数学验证与提示数据披露](archive/2026-11-22.md)
- [2026-11-21 · AI 安全、研究评测与市场信号更新](archive/2026-11-21.md)
- [2026-11-20 · AI 开始接手桌面操作，模型工具链与算力合作同步扩展](archive/2026-11-20.md)
- [2026-11-19 · AI 产品扩展与企业基础设施更新](archive/2026-11-19.md)
- [2026-11-18 · 模型、企业 AI 与算力更新](archive/2026-11-18.md)
- [2026-11-17 · 模型发布、Agent 产品与 AI 基建治理](archive/2026-11-17.md)
- [2026-11-16 · 平台治理、云服务恢复与芯片出口审查](archive/2026-11-16.md)
- [2026-11-14 · AI 数据、代理支付与基础设施的新进展](archive/2026-11-14.md)
- [2026-11-13 · 模型进入产品，AI 基础设施继续扩张](archive/2026-11-13.md)
- [2026-11-12 · 本地智能体、机器人模型与多模态决策工具更新](archive/2026-11-12.md)
- [2026-11-11 · 前沿模型、企业智能体与 AI 芯片更新](archive/2026-11-11.md)
- [2026-11-10 · 模型、算力与 AI 工具迎来新一轮更新](archive/2026-11-10.md)
- [2026-11-09 · AI 供电、监管与芯片治理出现新进展](archive/2026-11-09.md)
- [2026-11-08 · 助手工作区、折叠屏应用与 AI 算力项目](archive/2026-11-08.md)
- [2026-11-07 · AI 走进实验室、助手与制造现场](archive/2026-11-07.md)
- [2026-11-06 · AI 安全、机器人与算力建设迎来新进展](archive/2026-11-06.md)
- [2026-11-05 · AI 工具走向工程、研究与企业系统](archive/2026-11-05.md)
- [2026-11-04 · AI 进入工程、教育与企业工作流](archive/2026-11-04.md)
- [2026-11-03 · 模型、算力基础设施与企业 AI 应用继续推进](archive/2026-11-03.md)
- [2026-11-01 · 开放模型、智能体与安全机制迎来新进展](archive/2026-11-01.md)
- [2026-10-29 · 前沿模型、智能体工具与企业部署继续扩展](archive/2026-10-29.md)
- [2026-10-28 · 模型研究、企业代理与 AI 基础设施的多线推进](archive/2026-10-28.md)
- [2026-10-27 · 企业 AI 加入流程与数据层，终端和资本市场出现新动作](archive/2026-10-27.md)
- [2026-10-26 · AI 正在进入工具、数据与日常工作](archive/2026-10-26.md)
- [2026-10-23 · 模型能力向前一步，工具与证据也要跟上](archive/2026-10-23.md)
