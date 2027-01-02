# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2027-01-02。共 50 期、362 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2027-01-02 08:08 UTC+8；OpenRouter 页面标记截至 2027-01-01，用量窗口为 2027-01-01 00:00 至 2027-01-02 00:00 UTC，共 24 个完整小时。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.001 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 16.6T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 页面标记 2027-01-01，最近 24 个完整小时 |
| 开源关注 | 192,153 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 23,854,738 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2027-01-02

**Arcee 发布循环基座模型，开源智能体更新会话与工作流**

Arcee 发布 Neo-Flash 和 Neo-Lite；Qwen Code、Hermes Agent、OpenClaw 和 AutoGPT 更新。

每日精选，第 050 期。收录范围：2027-01-01 08:00 之后至 2027-01-02 08:00（Asia/Singapore）。
实际首次整理：2027-01-02 08:14 UTC+8。

## 本期讲透

### Arcee 发布 Neo 基座模型，Flash 采用循环层

![两款基座的训练与激活规模。Neo-Lite：206B 总参数，每 token 激活 4.07B，训练 65T tokens；Neo-Flash：426B 总参数，单次激活 7.04B，训练 18T tokens；Flash 循环：13.19B 激活量，中间层共运行三遍，计入重复使用](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/arcee-neo-flash-lite-base-20270101.svg)

参数和训练量来自 Arcee；Flash 的循环激活量计入重复计算。

Arcee 发布 Neo-Flash-Base 和 Neo-Lite-Base。团队称 Flash 在训练后段引入循环层，Lite 则扩展了训练数据量。

Arcee 在新加坡时间 1 月 2 日 01:00 发布 Neo-Flash-Base 和 Neo-Lite-Base，称它们是 Trinity 之后第二代预训练模型。Flash 有 4260 亿总参数，单次通过激活约 70.4 亿参数；中间层循环后，每个 token 的权重激活量按重复计算约为 131.9 亿。Lite 有 2060 亿总参数，每个 token 激活约 40.7 亿。

团队称 Flash 在 18 万亿个 token 的训练中，最后 7.5 万亿 token 使用中间层循环，让这些层共运行三遍，使 48 层模型的有效深度扩至 96 层。训练先使用 64K 上下文，再用 3 万亿 token 做 512K 上下文训练；Lite 的训练量为 65 万亿 token。

这些是基座模型，适合有算力的团队下载权重做评测或继续训练。Arcee 报告了内部评测和训练效率结果，尚不能据此推断对话模型在真实业务中的效果；循环带来的推理成本也需按硬件和任务实测。

**相较之前，变化在哪里？** Trinity Large 每次选择 256 个路由专家中的 4 个；Neo-Flash 选择 576 个中的 4 个，并在训练后段加入中间层循环。

**现在谁能用？** 有足够算力的团队可获取基座权重，用于继续训练和评测；它们不是开箱即用的对话产品。

**还有什么没验证？** 训练效率与评测由 Arcee 报告。循环后的推理成本、长上下文和真实业务表现仍需按目标环境独立验证。

分类：模型；状态：已发布基座权重，性能由团队报告；原文日期：2027-01-01。

来源：[Arcee AI 发布文章](https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base)

## 精选快讯

### 1. Qwen Code 0.36 更新会话设置与权限审批

![会话设置如何生效。输入框：推理强度，托管会话可预览和切换；重载运行时：现有 ACP 会话，忙碌会话可能需空闲后重载；只读命令：按条件审批，询问模式下按规则与路径判断](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/qwen-code-0360-20270101.svg)

版本说明及后续实现区分询问和 Auto 模式；已授权规则会影响审批。

Qwen Code 0.36.0 为托管会话加入推理强度控制，并调整 Web Shell 重载和只读命令的审批行为。

Qwen Code 1 月 1 日发布 0.36.0。托管会话可在输入框预览和切换推理强度或开关思考；Web Shell 重载运行时可将工作区的权限、审批模式、工具、提供方、钩子和技能设置应用到现有 ACP 会话。忙碌会话可能只应用部分设置，空闲后需再次重载。

在逐次询问的权限模式下，未被已有规则覆盖的只读命令若使用未知选项或读取允许范围外的路径，会要求审批。Auto 模式仍放行普通跨工作区读取，但会对已知敏感位置要求确认。带扩展包的外部 Worker 默认可运行后台 Shell 和 Monitor；其他 Worker 的开关仍默认关闭。

分类：开源；状态：版本已发布；原文日期：2027-01-01。

来源：[Qwen Code 0.36.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.36.0)
来源：[Qwen Code 后台任务默认设置](https://github.com/QwenLM/qwen-code/pull/23474)
来源：[Qwen Code 会话重载实现](https://github.com/QwenLM/qwen-code/pull/23309)
来源：[Qwen Code 只读审批实现](https://github.com/QwenLM/qwen-code/pull/23195)
来源：[Qwen Code Auto 模式审批修订](https://github.com/QwenLM/qwen-code/pull/23281)

### 2. Hermes Agent 1.1.3 将本地转写设为默认

![市场与语音的两项变化。智能体市场：13 个预设，各自保留聊天与设置，例行任务初始暂停；本地转写：75 种语言，团队称按语言下载约 35 MB 模型；已知问题：双窗口显示，消息可能短暂错序或重复显示](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/hermes-agent-113-stable-20270101.svg)

数量和大小来自发布说明；双窗口显示问题仍存在。

Hermes Agent 发布 1.1.3 稳定版，桌面市场新增预设智能体，本地转写成为默认选项。

Hermes Agent 在新加坡时间 1 月 2 日 03:26 发布 1.1.3 稳定版。发布说明称，市场的 Agents 页提供 13 个预设智能体，添加后各自保留聊天和设置；例行任务初始暂停，模型密钥需用户选择才复制。

新版默认使用本地 TinyASR 转写，团队称可识别 75 种语言，按需下载约 35 MB 的语言模型。此前由系统自动指向 Nous 订阅的设置会迁移；用户自行选择的语音引擎保留。发布说明同时列出双窗口打开同一聊天时的短暂重复显示问题。

分类：开源；状态：稳定版已发布；原文日期：2027-01-01。

来源：[Hermes Agent 1.1.3 发布说明](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.3)

### 3. OpenClaw 更新接入流程，增加 OpenRouter 免费入门

![免费入口先验证再切换。连接：OpenRouter 登录，没有模型连接时提供免费开始选项；验证：首次回复，成功后才切换默认模型；保留：已有密钥，付费备用模型仍可能计费](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openclaw-20261227-20270101.svg)

官方文档说明每日限额和数据使用条件；付费备用模型可能收费。

OpenClaw 2026.12.27 修补版在无模型连接时提供 OpenRouter 免费入门，并修复部分聊天与更新问题。

OpenClaw 1 月 1 日发布 2026.12.27。终端和网页引导在没有 AI 连接时提供免费开始选项，用户可登录 OpenRouter；每日限额和模型的数据使用条件仍适用，已配置的付费备用模型可能产生费用。

发布说明称，设置流程保留已有密钥，免费模型首次回复成功后才切换默认值。版本还修复了关闭浏览器标签后部分回复失败的问题，以及作为系统服务运行的 Linux 网关在后续更新时丢失回复的问题。更新相关修复从安装该版本后的后续更新开始生效。

分类：开源；状态：修补版已发布；原文日期：2027-01-01。

来源：[OpenClaw 版本记录](https://github.com/openclaw/openclaw/releases/tag/v2026.12.27)
来源：[OpenClaw 官方发布文档](https://docs.openclaw.ai/releases/2026.12.27)

### 4. AutoGPT 0.12.32 修复工作流账户与时间设置

![工作流修复的两个重点。步骤连接：保留账户，保留仍适用的本人连接及所选文件；计划时间：午夜 12 点，修正显示和保存时的时间偏差；升级范围：无迁移，发布说明称无数据库或配置变更](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/autogpt-01232-20270101.svg)

发布说明建议此前由 Otto 修改过工作流的用户检查账户。

AutoGPT Platform 0.12.32 修复 Otto 修改工作流时丢失仍适用的本人连接和所选文件的问题，并修正午夜时间显示。

AutoGPT Platform 在新加坡时间 1 月 2 日 07:08 发布 0.12.32。发布说明称，Otto 修改工作流时原先会移除步骤里连接的账户和选中的 Google Drive 文件。修复后，原有步骤中属于本人且仍适用的连接及其所选文件会保留；连接不再适用时，用户仍需重新连接。

版本还修复工作流计划将午夜 12 点显示为上午 9 点、甚至可能按错误时间保存的问题，并调整开启系统减少动态效果时的界面显示。维护者建议曾让 Otto 修改工作流的用户检查步骤是否仍关联账户；本次没有数据库或配置变更。

分类：开源；状态：修补版已发布；原文日期：2027-01-01。

来源：[AutoGPT Platform 0.12.32](https://github.com/Significant-Gravitas/AutoGPT/releases/tag/autogpt-platform-beta-v0.12.32)
来源：[AutoGPT 工作流修复实现](https://github.com/Significant-Gravitas/AutoGPT/pull/19163)

## GitHub 今日关注

采集时间：2027-01-02 08:00 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [physicsdolphin/nv-uefi-unlocker](https://github.com/physicsdolphin/nv-uefi-unlocker) · 1,564 stars today · 9,524 total Stars · 646 forks
2. [mattpocock/skills](https://github.com/mattpocock/skills) · 1,051 stars today · 364,786 total Stars · 30,849 forks
3. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) · 909 stars today · 228,320 total Stars · 11,923 forks
4. [t8y2/motty](https://github.com/t8y2/motty) · 124 stars today · 6,893 total Stars · 625 forks
5. [AlexsJones/llmfit](https://github.com/AlexsJones/llmfit) · 45 stars today · 42,460 total Stars · 2,812 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**firecrawl/firecrawl**：Firecrawl 提供网页抓取、Markdown 输出及本地 MCP 服务，云端另有搜索等功能。 适合：适合给需要读取网页的智能体接入结构化内容。 项目原始资料：[项目文档](https://github.com/firecrawl/firecrawl/blob/main/README.md)。

**AlexsJones/llmfit**：llmfit 检测 CPU、内存和 GPU 等配置，推荐可运行的模型与量化版本。 适合：适合在本机或集群部署前做硬件与模型匹配。 项目原始资料：[项目文档](https://github.com/AlexsJones/llmfit/blob/main/README.md)。

**历史归档**

- [2027-01-02 · Arcee 发布循环基座模型，开源智能体更新会话与工作流](archive/2027-01-02.md)
- [2027-01-01 · 千问更新语音服务，开源推理工具扩展多模态支持](archive/2027-01-01.md)
- [2026-12-31 · 千问更新图像编辑，开源工具扩展智能体运行能力](archive/2026-12-31.md)
- [2026-12-30 · 语音模型开放权重，Google 披露测试环境入侵](archive/2026-12-30.md)
- [2026-12-29 · WEX 公开智能体网关实践，AI 法草案进入初审](archive/2026-12-29.md)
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
