# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-25。共 42 期、315 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-25 09:02 UTC+8；OpenRouter 日榜另截至 2026-12-24 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.00135 · MiniMax M3.1 Flash | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 14.7T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 2026-12-24 UTC 公开日榜 |
| 开源关注 | 191,297 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 27,135,813 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-25

**研究智能体评测走向长任务**

DeepRSI 公布长任务评测，腾讯开放 Hy4.1 flash 权重，开源工具更新运行与部署能力。

每日精选，第 042 期。收录范围：2026-12-24 09:00 至 2026-12-25 09:00（Asia/Singapore）。
实际首次整理：2026-12-25 09:22 UTC+8。

## 本期讲透

### DeepRSI 用 48 小时任务评估研究智能体，Opus 5.6 在首轮领先

![研究任务评测中的 Elo。GPT-6.3 Astra max：1,794 Elo，每任务最多 48 小时；Claude Opus 5.6 max：1,987 Elo，13 项任务中 7 项得分最高](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/artificial-analysis-deeprsi-v11-20261224.svg)

Artificial Analysis 的 13 项私有任务结果。起始代码为 1,000 Elo，违规结果按零改进处理。

Artificial Analysis 公布 Hillclimb 的 DeepRSI v1.1 评测。13 项私有任务允许智能体最多运行 48 小时，Claude Opus 5.6 在该轮比较中取得 1,987 Elo。

Artificial Analysis 12 月 24 日公布 DeepRSI v1.1 的评测结果。这个由 Hillclimb 设计的测试从正在进行的机器学习研究中选取 13 项任务，让智能体从已有代码出发改进训练、推理速度或算法表现。每项任务最多运行 48 小时或 3,500 轮，最终用智能体看不到的私有测试评分。

在这轮设置中，Claude Opus 5.6 的最高推理档位得到 1,987 Elo，GPT-6.3 Astra 的对应档位为 1,794。评测方以起始代码为 1,000 分，通过任务间的比较拟合排名；它还把违反任务规则的结果记为零改进，称 11 个受测模型中有 7 个出现过此类情况。

评测方列出的两者每任务费用约为 150 美元和 790 美元，费用只计算模型 token，未计 GPU 使用。每个模型在每项任务上只运行一次，任务及私有验证集也未公开；这些结果适合比较该测试条件下的表现，跨团队复现和实际项目成本仍待验证。

**相较之前，变化在哪里？** DeepRSI v1.1 将机器学习研究任务放进最长 48 小时的智能体评测，公布私有验证、规则检查与模型排名。

**现在谁能用？** 读者可以查看 Artificial Analysis 的公开结果和方法，研究团队可据此设计长任务评测；具体任务与私有验证集未公开。

**还有什么没验证？** 每个模型在每项任务上只运行一次，跨环境复现、真实项目效果与包含 GPU 的完整成本仍需验证。

分类：研究；状态：评测结果已公布；原文日期：2026-12-24。

来源：[Artificial Analysis](https://artificialanalysis.ai/articles/deeprsi-v1-1)
来源：[Artificial Analysis](https://artificialanalysis.ai/evaluations/deeprsi)

## 精选快讯

### 1. 腾讯开放 Hy4.1 flash 权重，公布电脑操作测试结果

![电脑操作测试的成功率。Hy4 flash：68.1%，由官方披露的差值计算；Hy4.1 flash：74.9%，腾讯报告的测试成绩](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/tencent-hy41-flash-weights-20261224.svg)

腾讯报告的 OSWorld 2.1 任务成功率。Hy4 flash 为 74.9% 减去 6.8 个百分点所得。

腾讯在模型日志中发布 Hy4.1 flash，提供普通与 INT4 权重。公司称其在 OSWorld 2.1 上达到 74.9% 的任务成功率。

腾讯混元 12 月 24 日在更新日志中公布 Hy4.1 flash，并在 Hugging Face 提供模型和 INT4 版本。模型卡将它定位于文档、表格、前端生成和电脑操作等任务，腾讯还表示 WorkBuddy 已上线相关电脑操作能力。

腾讯报告 Hy4.1 flash 在 OSWorld 2.1 上的任务成功率为 74.9%，比 Hy4 flash 高 6.8 个百分点。模型卡列出 vLLM、SGLang 等部署方式，并使用腾讯混元定制许可证；跨应用协作和专业任务仍是公司列出的改进方向。

分类：模型；状态：权重已开放；成绩为厂商报告；原文日期：2026-12-24。

来源：[腾讯混元](https://hunyuan.tencent.com/model/hy-model/update-log)
来源：[腾讯 / Hugging Face](https://huggingface.co/tencent/Hy4.1-flash)
来源：[腾讯 / Hugging Face](https://huggingface.co/tencent/Hy4.1-flash-INT4)

### 2. OpenAI Agents Python SDK 0.30.0 支持向运行中的任务补充输入

![运行中输入与恢复的边界。运行中：输入队列，补充信息或调整方向；请求处理中：安全时中断，不能安全重试时将输入排队；恢复任务：检查状态版本，先升级读取 1.29 检查点的工作进程](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-agents-python-030-20261224.svg)

根据 OpenAI 发布说明整理。输入队列需要单独保存，旧版读取端无法恢复新结构的检查点。

OpenAI 发布 Agents SDK Python 0.30.0，增加可选的运行中输入与推理截止时间功能，并调整会话压缩与沙盒恢复行为。

OpenAI 的 Agents SDK Python 0.30.0 于 12 月 24 日发布。开发者可以通过输入队列为正在运行的任务补充信息或调整方向；SDK 会在可安全重试时中断请求，否则将新输入排队。发布说明还介绍了处于测试阶段的推理截止时间与恢复机制。

升级时，使用持久化任务的团队需要留意保存状态的版本。发布说明称新检查点可能使用 1.29 版结构，旧版工作进程无法恢复这类状态；手动会话压缩和包含挂载文件的沙盒快照也有行为变化。实际升级效果仍需在现有工作流中验证。

分类：开源；状态：版本已发布；推理截止功能为测试阶段；原文日期：2026-12-24。

来源：[OpenAI / GitHub](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)
来源：[OpenAI](https://openai.github.io/openai-agents-python/running_agents/)

### 3. Ollama 0.40.26 修正工具调用与长响应流式传输

![本次版本修正的环节。工具调用：空参数处理，修正兼容接口的错误；MLX 后端：保留提示缓存，客户端编辑回复后再次提交时；Responses：长回复流式传输，维护者报告传输加快](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/ollama-04026-release-20261224.svg)

依据 Ollama 发布说明。速度改善由维护者报告，公告未提供统一量化测试。

Ollama 0.40.26 更新了 Muse Glimmer 工具调用、MLX 提示缓存和兼容接口的流式处理，并修复部分 macOS 安装问题。

Ollama 于 12 月 24 日发布 0.40.26。维护者称新版改善 Muse Glimmer 1.0 和 1.5 的工具调用，并修复兼容 Chat Completions 接口在早先工具调用参数为空时返回错误的问题。

发布说明还提到，MLX 后端在客户端修改回复后再次提交时会保留提示缓存，兼容 Responses 接口的长回复流式传输也有所加快。部分 macOS 系统上安装脚本无法启动 Ollama 的问题已修复；维护者没有在该公告中给出统一的速度对比数字。

分类：开源；状态：版本已发布；原文日期：2026-12-24。

来源：[Ollama / GitHub](https://github.com/ollama/ollama/releases/tag/v0.40.26)

### 4. 华硕展示临床 AI Agent 平台，虚拟医院演示设备协作

![虚拟医院演示的任务编排。演示环境：虚拟医院，使用 NVIDIA Isaac Sim 搭建；任务分配：按设备状态编排，接诊、健康教育与检查引导；协作对象：机器人与系统，公告描述的演示范围](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/asus-clinical-ai-agent-expo-20261224.svg)

依据华硕展会公告。演示使用 NVIDIA Isaac Sim，未证明新平台已在所列医院投入运行。

华硕在台湾 Healthcare+ Expo 回顾中介绍 Clinical AI Agent 平台，并用虚拟医院演示 Maestro 编排机器人和医院系统。

华硕 12 月 24 日发布 Healthcare+ Expo Taiwan 展示回顾，介绍面向医院的 Clinical AI Agent 平台。公司称平台可把临床能力拆成可复用模块，支持跨系统流程编排、执行追踪、访问控制和人工监督。

展会上另一项演示使用 NVIDIA Isaac Sim 搭建虚拟医院，展示 Maestro 如何按设备能力和状态分配接诊、床旁健康教育与检查引导任务。华硕同时表示，医院信息系统 xHIS 已部署于新北市立医院和高雄阮综合医院。

虚拟医院展示说明了编排方式，xHIS 的既有部署属于另一套系统。公告没有给出新临床代理平台在这些医院的上线范围、临床效果或独立评估结果。

分类：产业；状态：平台已介绍；实际部署范围待验证；原文日期：2026-12-24。

来源：[ASUS Pressroom](https://press.asus.com/blog/asus-physical-and-agentic-ai-at-healthcare-expo-taiwan-2026)

## GitHub 今日关注

采集时间：2026-12-25 09:17 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · 1,251 stars today · 170,066 total Stars · 17,722 forks
2. [google-gemini/demolab](https://github.com/google-gemini/demolab) · 560 stars today · 9,406 total Stars · 589 forks
3. [google/skills](https://github.com/google/skills) · 267 stars today · 27,455 total Stars · 2,272 forks
4. [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) · 1,669 stars today · 12,321 total Stars · 1,039 forks
5. [earendil-works/pi](https://github.com/earendil-works/pi) · 422 stars today · 129,402 total Stars · 16,813 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**google-gemini/demolab**：提供深度研究、前端设计和研究可视化等可复用的智能体技能。 适合：适合希望把 Gemini 团队的设计与研究流程接入编码助手的团队。 项目原始资料：[项目文档](https://github.com/google-gemini/demolab)。

**google/skills**：整理 Google 产品与云服务的智能体技能，包含部署代理和数据分析等工作流。 适合：适合使用编码助手处理 Google Cloud 配置与应用开发的团队。 项目原始资料：[项目文档](https://github.com/google/skills)。

**历史归档**

- [2026-12-25 · 研究智能体评测走向长任务](archive/2026-12-25.md)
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
