# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-24。共 41 期、310 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-24 09:00 UTC+8；OpenRouter 日榜另截至 2026-12-23 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.00135 · MiniMax M3.1 Flash | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 15.7T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 2026-12-23 UTC 公开日榜 |
| 开源关注 | 191,215 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 27,619,073 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-24

**模型走向协作、开放与实测**

GPT-Ada 进入有限伙伴渠道，Dory2.0 与 GLM-5.4 开放权重，Kimi K3.2 Flash 开始进入产品。

每日精选，第 041 期。收录范围：2026-12-20 09:00 至 2026-12-24 09:00（Asia/Singapore）。
实际首次整理：2026-12-24 09:13 UTC+8。

## 本期讲透

### OpenAI 披露 GPT-Ada 参与两项物理研究，并开放有限预览

![GPT-Ada 的当前开放范围。12 月 21 日：Voyager 计划，面向企业和研究机构伙伴；研究材料：两项预印本，宇宙模型与格点理论方法；代码工具：Copilot 私有预览，仅限有限客户](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-voyager-gpt-ada-physics-preview-20261221.svg)

OpenAI 与 GitHub 公告中的访问范围；研究结论仍待后续验证。

OpenAI 将 GPT-Ada 作为 Voyager 合作计划首个模型，并介绍两项相关理论物理预印本；GitHub 同日向有限客户开放 Copilot 私有预览。

OpenAI 于 12 月 21 日介绍 Voyager，计划向特定企业和研究机构伙伴提供正在开发的前沿 AI 能力，并以 GPT-Ada 作为该项目首个模型。OpenAI 同日披露，两项理论物理预印本记录了研究人员使用 GPT-Ada 探索 M 理论中的宇宙加速膨胀模型，以及面向标准模型粒子实时模拟的哈密顿形式；GitHub 也宣布向有限客户开放 GPT-Ada 的 Copilot 私有预览，用于复杂、长时间的编码任务。

公告时，对外入口仍是机构合作或有限的 Copilot 私有预览，尚未面向普通用户普遍开放。两项成果处于预印本阶段，独立复现、在真实硬件上运行全规模粒子模拟的结果，以及后续扩大公开范围的时间表，都还没有由这些材料确认。

**相较之前，变化在哪里？** OpenAI 将 GPT-Ada 作为 Voyager 的首个模型提供给合作伙伴，并为有限 GitHub Copilot 客户开启私有预览；同时公开其参与的两项物理研究材料。

**现在谁能用？** Voyager 面向受邀企业与研究机构；Copilot 公告所说的是有限客户私有预览，普通用户尚无普遍开放入口。

**还有什么没验证？** 两项物理工作仍处预印本阶段；独立复现、全规模硬件模拟、普遍可用时间和常规生产效果尚未确认。

分类：研究；状态：有限合作与私有预览；原文日期：2026-12-21。

来源：[OpenAI](https://openai.com/index/voyager/)
来源：[OpenAI](https://openai.com/index/gpt-ada-physics/)
来源：[GitHub Changelog](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/)
来源：[arXiv](https://arxiv.org/abs/2612.30255)
来源：[OpenAI](https://cdn.openai.com/pdf/e30847dd-30ae-4b10-94c2-d0797c97be47/hamiltonian-formulation-of-chiral-lattice-gauge-theories.pdf)

## 精选快讯

### 1. NVIDIA 发布可调推理深度的 Dory2.0 4B 模型

![Dory2.0 4B 推理配置。参数规模：4B，单一模型检查点；循环次数：1–4 次，推理时调节计算量；上下文：最高 256K，官方模型卡规格；权重格式：BF16 / NVFP4 / GGUF，NVIDIA 公布的格式](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/nvidia-nemotron-dory2-4b-release-20261222.svg)

规格来自 NVIDIA 官方研究页和模型卡；性能基准为 NVIDIA 自测。

Nemotron Labs 发布 Dory2.0 4B，可在推理时让共享层循环一至四次，以单一检查点调节计算量；权重提供多种格式。

NVIDIA 于 12 月 22 日发布 Nemotron-Labs Dory2.0 4B。它把一组共享层在每个 token 上循环一至四次，让使用者在同一模型检查点中调节推理计算量；官方页面列出的上下文上限为 256K token，权重提供 BF16、NVFP4 和 GGUF 格式。

NVIDIA 报告称，增加循环次数可改善其评测中的部分准确率，并在四次循环时比一次循环少生成 44% 的输出 token。模型卡把许可列为 OpenMDW 1.1；这些性能结果来自 NVIDIA 自己的测试设置，仍需按实际任务、硬件与服务框架独立评估。

分类：模型；状态：开放权重发布；原文日期：2026-12-22。

来源：[NVIDIA Nemotron](https://research.nvidia.com/labs/nemotron/dory2.0/)
来源：[NVIDIA / Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)

### 2. Kimi K3.2 Flash 上线应用，API 与权重仍待开放

![Kimi K3.2 Flash 上线进度。上下文：1M token，Moonshot 公布规格；输入方式：图像与视频，原生支持；应用入口：四个 Kimi 产品，逐步 rollout，最长 12 小时；独立指数：43 分，AA Index v5.1；约 277K 输出 token/任务](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/moonshot-kimi-k32-flash-launch-20261222.svg)

产品规格来自 Moonshot；独立指数与输出 token 用量来自 Artificial Analysis。

Moonshot AI 推出首款 Flash 系列模型，支持百万 token 上下文与图像、视频输入；独立评测显示其指数成绩与较高输出 token 用量并存。

Moonshot AI 于 12 月 22 日推出 Kimi K3.2 Flash，定位为更快、成本更低的日常工作模型，支持 1M token 上下文以及图像和视频输入。公司表示模型已开始进入 Kimi Work、Kimi Code、Kimi.com 和 Kimi App，用户端 rollout 可能需要最多 12 小时；API 与权重则计划在随后数周开放。

Artificial Analysis 的独立评测给 K3.2 Flash 的 Intelligence Index v5.1 打出 43 分，同时记录每项任务约 277K 个输出 token，约为 K3.1 Pro 的 3.4 倍。该指数汇总多个任务，不能直接代替具体工作负载测试；Moonshot 也表示 K3.1 Pro 在更难任务上仍更强。

分类：产品；状态：应用 rollout；API 与权重待发布；原文日期：2026-12-22。

来源：[Moonshot AI](https://www.kimi.com/en/blog/kimi-k3-2-flash)
来源：[Artificial Analysis](https://artificialanalysis.ai/models/kimi-k3-2-flash)

### 3. Z.ai 开放 GLM-5.4 权重，许可证为定制条款

![权重开放后的使用边界。参数规模：754B，官方模型卡规格；上下文：1M token，Z.ai 文档规格；授权类型：定制 License，Hugging Face 标记为 other；MaaS 条件：收入超 10 亿美元，商用前须通过 Z.ai 安全审查](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/zai-glm54-weights-release-20261223.svg)

模型参数、上下文与使用条件来自官方模型卡、文档及许可证。

GLM-5.4 的 754B 参数权重已出现在 Z.ai 官方 Hugging Face 仓库；许可允许多种使用，但大型模型即服务商用需先通过安全审查。

Z.ai 的 GLM-5.4 官方 Hugging Face 仓库于 12 月 23 日加入完整权重文件，模型卡标注 754B 参数，并列出 Transformers、vLLM 与 SGLang 等部署路径。这使模型从托管 API 服务扩展到可下载权重的形式；GLM-5.4 支持 1M token 上下文的规格也列在 Z.ai 文档中。

随仓库发布的 GLM-5.4 License 允许使用、修改、分发和部署，但不是标准开放源码许可证。若被许可方或关联方经营模型即服务业务，且连续 12 个月合计收入超过 10 亿美元，任何商业用途前都必须通过 Z.ai 安全审查；其他部署与评测结果仍需用户自行验证。

分类：模型；状态：开放权重；定制许可证；原文日期：2026-12-23。

来源：[Z.ai / Hugging Face](https://huggingface.co/zai-org/GLM-5.4)
来源：[Z.ai / Hugging Face](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE)
来源：[Z.ai / Hugging Face](https://huggingface.co/zai-org/GLM-5.4/commits/main)
来源：[Z.ai Developer Documentation](https://docs.z.ai/guides/llm/glm-5.4)

**历史归档**

- [2026-12-24 · 模型走向协作、开放与实测](archive/2026-12-24.md)
- [2026-12-20 · 开放模型、多模态产品与代理研究更新](archive/2026-12-20.md)
- [2026-12-11 · 智能眼镜开售，企业 AI 助手扩展连接器](archive/2026-12-11.md)
- [2026-12-10 · 企业代理进入办公套件，荷兰游说芯片出口提案](archive/2026-12-10.md)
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
