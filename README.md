# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-28。共 45 期、332 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-28 08:00 UTC+8；OpenRouter 页面标注 Usage data through 2026-12-27，最近 24 个完整小时为 2026-12-27 00:00 至 2026-12-28 00:00 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.00135 · MiniMax M3.1 Flash | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 19.3T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 公开日榜，页面标注截至 2026-12-27 |
| 开源关注 | 191,625 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 26,167,715 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-28

**OpenAI 公开 BSD 手稿，智能体与推理工具更新**

OpenAI 发布一批数学手稿，证明仍待独立核验。AutoGPT、llama.cpp、claude-mem 与 Ultralytics 更新工具和推理流水线。

每日精选，第 045 期。收录范围：2026-12-27 09:00 之后至 2026-12-28 08:00（Asia/Singapore）。
实际首次整理：2026-12-28 08:50 UTC+8。

## 本期讲透

### OpenAI 数学仓库公开八篇 BSD 相关手稿，完整证明仍待独立核验

![从秩结果到完整公式主张。标注 12 月 19 日：秩结果，作者称尚未一般性确定首项系数；12 月 27 日：合并八篇手稿，请求 #11 附 Lean 形式化材料；后续核验：独立审查，核对证明与形式化陈述是否对应](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-bsd-formalizations-20261227.svg)

来源为 OpenAI 仓库记录；完整公式的证明尚待独立核验。

OpenAI 合并一批涉及 BSD 公式的手稿和 Lean 形式化材料。作者声称覆盖数域上的阿贝尔簇，外部数学家仍需核验。

OpenAI 的公开数学仓库在 12 月 27 日合并第 11 号合并请求，加入八篇在仓库中标注日期为 12 月 25 日的数学手稿及 Lean 形式化材料。作者称主要结果给出了数域上阿贝尔簇的 Birch–Swinnerton-Dyer 公式，包括 L 函数在 1 处的消失阶数与首项系数。

仓库中标注 12 月 19 日的椭圆曲线秩结果，并未一般性确定首项系数。这次合并请求还列出 11 个 Comparator 陈述的索引，并提到对旧手稿中一处生成元计数的修订。

研究人员现在可以查看手稿、形式化陈述和证明文件。相关证明是否完整、形式化陈述与原数学问题是否完全对应，仍需独立检查。仓库也说明，部分比较结果在 Lean 之外使用。

**相较之前，变化在哪里？** 12 月 27 日合并的材料把此前秩结果未一般性确定的首项系数纳入作者声称的完整公式，并公开手稿和 Lean 文件。

**现在谁能用？** 数学研究者现在可以阅读手稿、检查形式化陈述和证明文件，并与旧版本对照。

**还有什么没验证？** 完整证明和形式化陈述与数学问题的对应关系仍需独立核验。作者注明部分比较结果在 Lean 之外使用。

分类：研究；状态：手稿已公开，证明待独立核验；原文日期：2026-12-27。

来源：[OpenAI math 合并请求](https://github.com/openai/math/pull/11)
来源：[OpenAI math 历史记录](https://github.com/openai/math/blob/5fb5af031f96140e0879663415a68e2969072960/history.md)
来源：[The Decoder](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/)

## 精选快讯

### 1. AutoGPT 平台更新连接器，Otto 可搜索较大的 MCP 工具列表

![连接与工具功能更新。连接块：Outlook 与 Xero，配置对应服务后使用连接块；工具搜索：MCP 工具列表，Otto 搜索已连接服务的全部工具；流程修复：审核通知与续跑，修复等待审核通知与续跑问题](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/autogpt-platform-01226-20261227.svg)

来源为项目发布说明；连接器需配置账户，电脑功能为受限预览。

AutoGPT Platform v0.12.26 更新 Outlook、Xero 等连接块，并改进 Otto 对大型 MCP 工具列表的检索。

AutoGPT 在 12 月 27 日发布 Platform v0.12.26 测试版。发布说明列出 15 个 Outlook 邮件和日历连接块，还增加了 Xero 发票与账单查询等操作，相关功能需要先配置各自的连接。

项目称 Otto 现在可搜索已连接 MCP 服务的全部工具，先前只搜索前 100 个。新版也修复了工作流等待审核时未通知、部分已答复流程未继续的问题。

自托管部署者需要为部分新连接器配置客户端信息。Windows 本地电脑预览仍只在已开启的账户中出现，发布说明没有把它列为所有用户均可用的功能。

分类：产品；状态：测试版已发布；原文日期：2026-12-27。

来源：[AutoGPT 发布说明](https://github.com/Significant-Gravitas/AutoGPT/releases/tag/autogpt-platform-beta-v0.12.26)

### 2. llama.cpp b13735 预发行版为 top-k 采样减少转换开销

![top-k 采样耗时。原实现：2.48 ms/token，提交者测试的采样耗时；新路径：0.22 ms/token，top-k 首先启用时](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/llama-cpp-b13735-20261227.svg)

提交者测试，AMD 5800X CPU，Gemma 3 270M Q8_0，top-k 40。单位毫秒/token，七次交错运行中位数。

llama.cpp b13735 预发行版包含 top-k 首先启用时直接处理 logits 的改动，开发者公布了 CPU 采样耗时对比。

llama.cpp 于 12 月 27 日 17:59 UTC（新加坡时间 28 日 01:59）发布 b13735 预发行版。该版本在 top-k 是首个启用的采样器时，尝试直接从 logits 选择候选，跳过部分数据结构转换和排序。

改动的合并请求以 AMD 5800X 纯 CPU 测试 Gemma 3 270M Q8_0。top-k 为 40 时，七次交错运行的采样耗时中位数从每 token 2.48 毫秒降到 0.22 毫秒。

这些数字来自提交者的特定采样测试，不能直接当作端到端推理加速幅度。其他硬件、模型及采样顺序仍需分别测量。

分类：开源；状态：预发行版已发布，性能数据由提交者报告；原文日期：2026-12-27。

来源：[llama.cpp 发布说明](https://github.com/ggml-org/llama.cpp/releases/tag/b13735)
来源：[llama.cpp 合并请求](https://github.com/ggml-org/llama.cpp/pull/32458)

### 3. claude-mem 17.21.0 为长会话增加可选的工具结果压缩

![工具记录保留方式。前置条件：已保存观察，先生成对应的观察记录；工具内容：保留时间线，仅折叠已完成的工具内容；对话发言：保留发言，用户与模型的发言继续保留](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/claude-mem-17210-20261227.svg)

来源为项目发布说明；模式默认关闭，节省幅度取决于会话。

claude-mem 17.21.0 增加默认关闭的 Endless Mode，并提供面向 Codex 等智能体的 Wire Gateway。

claude-mem 在 12 月 27 日发布 17.21.0。项目称新加入的 Endless Mode 会在工具调用及结果形成观察记录后，用一行时间线记录替代已完成的工具内容，保留用户和模型的发言。该模式默认关闭。

在 Claude Code 中，项目要求交互会话使用 2.1.347 或更高版本。Codex 等客户端可通过新 Wire Gateway 连接本地中继；项目说明中继会转发请求，并使用客户端自己的密钥。

发布者表示节省幅度随会话而变，部分短 Codex 会话反而更贵。连接不会随安装或更新自动启用，订阅登录的智能体也需要明确允许后才可连接。

分类：开源；状态：版本已发布，功能需主动启用；原文日期：2026-12-27。

来源：[claude-mem 发布说明](https://github.com/thedotmack/claude-mem/releases/tag/v17.21.0)
来源：[claude-mem Endless Mode 文档](https://docs.claude-mem.ai/endless-mode)

### 4. Ultralytics 8.4.263 更新跟踪流水线，Hailo 后端改用 InferModel

![跟踪与硬件更新。端到端延迟：8.900 → 8.693 ms/帧，187 组配对，项目自测；更快的配对：168 / 187 组，与 8.4.243 的配对比较；Hailo 后端：InferModel，单次实机验证范围见评论](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/ultralytics-84263-20261227.svg)

延迟为项目在 RTX PRO 6000 Blackwell 的配对总体均值。Hailo 实机验证范围见维护者评论。

Ultralytics 8.4.263 更新跟踪流水线并切换 Hailo 推理接口。项目报告的延迟变化和硬件验证均有特定测试范围。

Ultralytics 在 12 月 27 日发布 8.4.263，调整 UltralyticsTracker 与推理流水线，并将 Hailo 后端切换到 HailoRT 的 InferModel API。

项目在 RTX PRO 6000 Blackwell 上比较 8.4.263 与 8.4.243。187 组视频片段与模型配对、共 140,640 帧的端到端延迟总体配对均值从每帧 8.900 毫秒降至 8.693 毫秒，其中 168 组更快。数字来自项目作者的测试。

维护者称，贡献者在 Raspberry Pi 5 AI HAT+ 2 上对更新分支完成了一次推理验证。Hailo-8/8L 和部分 NMS 模型仍未做实机验证，其他设备上的表现需要另行测量。

分类：开源；状态：版本已发布，性能数据由项目报告；原文日期：2026-12-27。

来源：[Ultralytics 发布说明](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.263)
来源：[Ultralytics 跟踪优化合并请求](https://github.com/ultralytics/ultralytics/pull/28010)
来源：[Ultralytics Hailo 合并请求](https://github.com/ultralytics/ultralytics/pull/28017)
来源：[Ultralytics 维护者评论](https://github.com/ultralytics/ultralytics/pull/28017#issuecomment-8120263314)

## GitHub 今日关注

采集时间：2026-12-28 08:00 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 1,579 stars today · 20,996 total Stars · 2,830 forks
2. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 770 stars today · 8,947 total Stars · 822 forks
3. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) · 1,913 stars today · 126,639 total Stars · 11,475 forks
4. [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) · 675 stars today · 8,031 total Stars · 1,151 forks
5. [google/or-tools](https://github.com/google/or-tools) · 649 stars today · 15,942 total Stars · 2,747 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**Thysrael/Horizon**：按项目说明生成中英文新闻简报并展示新闻详情。 适合：希望自行配置新闻来源并定期整理简报的团队可先检查来源与配置。 项目原始资料：[项目文档](https://github.com/Thysrael/Horizon)。

**google/or-tools**：提供 CP-SAT、线性规划和车辆路径等组合优化工具。 适合：需要求解排班、路径或资源分配问题的开发者可评估相应求解器。 项目原始资料：[项目文档](https://github.com/google/or-tools)。

**历史归档**

- [2026-12-28 · OpenAI 公开 BSD 手稿，智能体与推理工具更新](archive/2026-12-28.md)
- [2026-12-27 · 机器人智能体公开强化学习权重，评测工具扩展配对比较](archive/2026-12-27.md)
- [2026-12-26 · Dify 测试智能体接入工作流草稿](archive/2026-12-26.md)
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
