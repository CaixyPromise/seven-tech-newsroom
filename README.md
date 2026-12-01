# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-01。共 29 期、242 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-01 09:01 UTC+8；OpenRouter 日榜另截至 2026-10-31 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.0006 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 7.09T Token · DeepSeek V4.1 Flash 1017 | OpenRouter 2026-10-31 UTC 公开日榜 |
| 开源关注 | 188,655 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 30,186,258 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-01

**开放模型、安全工具与算力建设出现新进展**

Mistral推出多模态检索模型，Ai2和Reflection开放研究工具；NVIDIA公布以色列算力建设计划，Anthropic宣布延后下一模型预训练并提出安全立法原则。

每日精选，第 029 期。收录范围：2026-11-29 09:00 至 2026-12-01 09:00（Asia/Singapore）；本期补齐上次发布截点后的消息，按原始来源日期与可核对时间核实。
实际首次整理：2026-12-01 11:23 UTC+8。
指标按实际保存的批次与采集时间查看。

## 1. Mistral 发布 Clipstral 多模态检索模型

![一个向量空间覆盖图像、视频与文本。模型规模：1.24B 参数，视觉 409M · 视频 50M · 文本 783M；输入：图像 / 视频 / 多语言文本，图像保留原始分辨率；视频按片段编码；用途：检索与分类，也可用于去重和数据集整理；授权：Apache 2.0，权重、推理代码与技术报告已开放](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/mistral-clipstral-2026-11-30.svg)

参数、输入和许可来自 Mistral 发布页；对比成绩为厂商自测。

Mistral 于 11 月 30 日发布 Mistral Multimodal Embed，别名 Clipstral。这款 12.4 亿参数模型把图像、视频片段和多语言文本编码到同一向量空间，面向跨媒体检索、分类和数据集整理。

公司称，模型可处理原始分辨率图像、视频帧和较长文本，权重、推理代码及技术报告已按 Apache 2.0 许可开放。Mistral 在自建的 37 项基准测试中报告了与其他开放权重编码器的比较结果；这些成绩来自厂商测试，实际效果仍取决于数据集和部署配置。

分类：开源；状态：开放权重已发布；厂商基准结果；原文日期：2026-11-30。

来源：[Mistral](https://mistral.ai/news/mistral-multimodal-embed/)

## 2. NVIDIA 与合作方公布以色列 AI 算力建设计划

![四家合作方按阶段扩建算力。合作方：4 家，Crusoe · Highrise AI · Nebius · SDS AI；规划规模：超过 200,000 块 GPU，Blackwell 与 Rubin；尚非全部投运；建设状态：已启动，NVIDIA 公告所述项目进度；上线阶段：至 2030 年，预计分阶段上线](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/nvidia-israel-ai-factories-2026-11-30.svg)

GPU 总量与时间表来自 NVIDIA 公告，属于计划容量。

NVIDIA 于 11 月 30 日宣布，将与 Crusoe、Highrise AI、Nebius 和 SDS AI 在以色列建设 AI 数据中心，计划分阶段部署超过 20 万块 Blackwell 与 Rubin GPU，相关设施预计到 2030 年陆续上线。

NVIDIA 称，项目已启动，目标是让当地企业、初创公司和研究人员获得训练与推理算力。公告中的总规模和上线时间属于合作方建设计划；各参与方的容量、资金与具体进度仍需以项目落地情况为准。

分类：基础设施；状态：建设计划；分阶段至 2030 年；原文日期：2026-11-30。

来源：[NVIDIA](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-and-Partners-Power-Israels-AI-Infrastructure-Buildout/default.aspx)
来源：[Associated Press](https://apnews.com/article/eb8da43ddb57206f53777f53a6b877fe)

## 3. Ai2 发布五款小型模型供研究训练过程

![同一训练方案下比较模型成长。模型数量：5 款，共享架构与训练方案；参数范围：275M–2.7B，小型混合架构语言模型；开放材料：检查点 / 代码 / 日志，另含评估结果与短架构实验；发布进度：第 1 项已公布，另外 3 项计划于本周陆续发布](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/ai2-olmicro-2026-11-30.svg)

规模与开放内容来自 Ai2；目前公布的是本周四项计划中的第一项。

艾伦人工智能研究所（Ai2）11 月 30 日发布 Olmicro，一个用于研究模型能力如何随规模和训练阶段变化的小型语言模型套件。套件包含五个采用共同架构和训练方案的混合模型，参数规模从 2.75 亿到 27 亿。

Ai2 同时开放训练过程中的检查点、代码、日志、评估结果和较短的架构实验，方便研究者在相近条件下比较模型变化或从中间检查点分支实验。Ai2 表示本周还会陆续公布另外三项工具；截至公告时，这些内容尚未发布。

分类：研究；状态：模型套件已发布；其余工具待发布；原文日期：2026-11-30。

来源：[Ai2](https://allenai.org/blog/beyond-the-model)

## 4. Reflection 开放模型安全评测与两项防护工具

![评测、生成监测与对话审核。ISE：15 类危害，公开提示集、规则与评分代码；ICP：350K 参数，生成中监测网络滥用；公司报告识别 93.1%；ICP 误报设定：5%，Reflection 内部测试条件；ICG：28.7B / 3.2B 激活，单张 80GB H100 可运行](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/reflection-project-iris-safety-2026-11-30.svg)

覆盖范围、参数及性能数字由 Reflection 发布；ICP 成绩是其内部测试结果。

Reflection 11 月 30 日通过 Project Iris 发布开放模型安全评测 ISE，并开放两项防护工具：Iris Cyber Probe（ICP）监测生成过程中的网络滥用，Iris Content Guard（ICG）则对完整对话进行分类审核。ISE 的提示集、评审规则和评分代码已公开。

Reflection 在内部测试中报告，ICP 在误报率设为 5% 时识别出 93.1% 的有害代理会话；公司报告其吞吐损失约 0.8%。ICG 有 287 亿总参数、32 亿激活参数，可在单张 80GB H100 上运行。上述数字来自 Reflection 自有测试，仍需外部复现；公司也提出由 NIST 制定开放权重模型的自愿安全标准。

分类：治理；状态：评测及工具已开放；性能为厂商自测；原文日期：2026-11-30。

来源：[Reflection](https://reflection.ai/project-iris/blog/iris-safety-release)
来源：[Reflection](https://reflection.ai/blog/iris-cyber-probe)

## 5. Anthropic 延后下一模型预训练并提出监管原则

![预训练延期与安全措施的时间点。原计划：11 月预训练，CEO 称为原时间安排；调整后：推迟至 1 月，至少六周，强化权重安全与对齐；自愿措施：14 天等待期，训练后暂缓用于改进后续模型；监管建议：5 项原则，评估、审计、外部监督与速度约束等](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/anthropic-model-training-delay-2026-11-30.svg)

训练计划及公司自愿措施为 Amodei 自述；立法内容为政策建议。

Anthropic CEO Dario Amodei 在 11 月 30 日发布的文章中表示，公司把下一模型的预训练从原计划的 11 月延后到 1 月，至少推迟六周，以加强模型权重安全和对齐工作。他称这一决定是主动采取的，并非由某起具体安全事件触发。

文章还提出风险评估、测试审计、嵌入式评估人员、限制递归自我改进速度和审慎推进前沿模型等立法方向。Amodei 同时称公司会先试行 14 天等待期，让能力显著提升的模型暂不用于增强后续模型；这是 Anthropic 的自愿措施和政策主张，不是已生效的行业规则。

分类：治理；状态：公司自述与政策建议；自愿措施试行；原文日期：2026-11-30。

来源：[Dario Amodei](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)
来源：[Axios](https://www.axios.com/2026/11/30/new-essay-pacing-ai-delay)

**历史归档**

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
