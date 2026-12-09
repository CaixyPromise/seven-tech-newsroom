# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-09。共 37 期、287 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-09 09:24 UTC+8；OpenRouter 日榜另截至 2026-12-08 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.0006 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 10.7T Token · DeepSeek V4.1 Flash 1017 | OpenRouter 2026-12-08 UTC 公开日榜 |
| 开源关注 | 189,648 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 31,503,964 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-09

**创作工具更新与企业 AI 治理提案**

本期关注 Canva 创意助手 Cora、Microsoft 对美国联邦 AI 安全立法的政策建议，以及 NVIDIA 与 Perplexity 在云端和本地运行代理的进展。

每日精选，第 037 期。收录范围：2026-12-08 09:00 至 2026-12-09 09:00（Asia/Singapore）；收录来源时间已核实落在该窗口内的消息。
实际首次整理：2026-12-09 09:25 UTC+8。
指标按实际保存的批次与采集时间查看。

## 1. Canva 推出 Cora，尝试让 AI 一次完成整套设计项目

![从简短需求到可编辑项目。输入：创意简报，可结合品牌资料与连接应用；执行：整项工作，一个 Agent 处理多个设计环节；输出：Canva Design，网页、演示、白板等格式；后续：继续编辑协作，元素可改，团队可共同完善](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/canva-cora-creative-assistant.svg)

Canva 对 Cora 功能与上线节奏的介绍；成本数据为厂商披露。

Canva 于 12 月 8 日发布创意助手 Cora，称它可从单个需求着手，在编辑器内完成网站、演示文稿、白板、视频和社交内容等项目。Canva 表示，Cora 以一个能处理完整项目的 Agent 为核心，生成内容采用 Canva Design Format，后续可逐项编辑并与团队协作。

Cora 可调用 Canva 自有的 Craft、Brush 模型及前沿推理模型，并能结合 Brand Kit 和 Slack、Gmail、Zoom 等连接应用的信息。Canva 称重建 AI 技术后，交付 AI 功能的成本最高降低 95%；这是公司披露的内部成本变化。产品从当天开始分批面向全球用户推出，Canva 的产品说明列出 Free 与 Pro 可用，其他套餐后续开放。

分类：产品；状态：产品发布与分批推出；原文日期：2026-12-08。

来源：[Canva Newsroom](https://www.canva.com/newsroom/news/cora-ai-creative-partner/)
来源：[Canva](https://www.canva.com/canva-cora/)

## 2. Microsoft 呼吁美国国会在 2027 年上半年推动 AI 安全立法

![公司提出的五项立法方向。能力边界：限制高风险能力，提出法律层面的约束；政府评估：前沿模型安全评估，监管建议之一；云端核验：了解高风险客户，由云服务商执行；准备协作：事件响应与国际合作，其余两项建议](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/microsoft-ai-safety-legislation.svg)

Brad Smith 白皮书所列提案，尚待国会讨论。

Microsoft 总裁 Brad Smith 于 12 月 8 日公布 AI 安全白皮书，呼吁美国国会在 2027 年上半年通过两党支持的综合性 AI 安全立法。白皮书提出五项方向：为最危险的 AI 能力设定法律限制、加强前沿模型安全监管与政府评估、要求云服务商了解高风险模型客户、建设事件响应能力，以及加强国际合作。

这是一份企业政策提案，并非已经生效的法规。Microsoft 主张由大型云平台承担高风险客户核验要求，并称其 Foundry 已对高风险能力采用更严格的账户控制；后续立法内容仍取决于国会讨论。

分类：治理；状态：公司政策提案；原文日期：2026-12-08。

来源：[Microsoft](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/)

## 3. Perplexity 扩展 Computer 的本地代理部署，NVIDIA 披露企业试点数据

![企业代理的云端与本地运行。云端：NVIDIA GPU，多模型企业查询与推理；本地：DGX / RTX，支持本地执行并可混合调用云端；内部试点：200 万+ 会话，NVIDIA 报告，平均 15 个动作/会话；商品匹配：95% → 99%，NVIDIA 内部案例所报准确率](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/nvidia-perplexity-computer-enterprise.svg)

200 万会话和匹配率变化均为 NVIDIA 披露的内部案例。

NVIDIA 于 12 月 8 日披露，Perplexity 正把 Computer 从云端扩展到本地设备，使用 NVIDIA GPU 和 Nemotron 开源模型。该公司称，本地版本可运行于 DGX Spark、RTX Spark PC 及 RTX GPU；企业也可在本地处理敏感工作，再按需切换到云端模型。

NVIDIA 表示，Perplexity 的平台已在公司内部试点中运行超过 200 万个会话，平均每次会话包含 15 个 Agent 动作；全球团队随后开始用于现场运营、战略规划和 IT 等工作。NVIDIA 还称，零售商品匹配准确率从 95% 提高到 99%，这是其内部案例数据，尚不能代表其他客户的独立评估结果。

分类：基础设施；状态：企业部署进展；原文日期：2026-12-08。

来源：[NVIDIA](https://blogs.nvidia.com/blog/perplexity-computer-accelerated-computing-productivity/)

**历史归档**

- [2026-12-09 · 创作工具更新与企业 AI 治理提案](archive/2026-12-09.md)
- [2026-12-08 · 美国提出 AI 暂停建议，企业软件供应链调查发布](archive/2026-12-08.md)
- [2026-12-07 · AI加密研究治理升温，代理产品披露使用进展](archive/2026-12-07.md)
- [2026-12-06 · 后量子迁移提速，量子产业投入加码](archive/2026-12-06.md)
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
