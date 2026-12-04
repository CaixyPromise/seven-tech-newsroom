# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-03。共 31 期、253 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-04 09:02 UTC+8；OpenRouter 日榜另截至 2026-12-03 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.0006 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 14.0T Token · DeepSeek V4.1 Flash 1017 | OpenRouter 2026-12-03 UTC 公开日榜 |
| 开源关注 | 189,023 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 30,690,053 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-03

**开发智能体升级，语音评测覆盖九种语言**

Qoder 更新协作式开发流程，ServiceNow 扩展多语语音基准；OpenAI 扩大 Dots 可用范围，Meta 为 Dating 加入 AI 个性化功能。

每日精选，第 031 期。收录范围：2026-12-02 09:00 至 2026-12-03 09:00（Asia/Singapore）；按原始来源时间戳筛选。
实际首次整理：2026-12-03 09:14 UTC+8。
指标按实际保存的批次与采集时间查看。

## 1. Qoder 0.6.1 整合工作模式并推出 QBot、Forge

![AI 团队从云端执行走向交付。任务输入：目标、上下文、验收，先明确交付要求；云端协作：QBot 持续处理，本地设备关闭时仍可运行；工程执行：Forge 拆解子任务，beta 支持并行与顺序协作；最终决策：用户验证与合并，高风险决策需确认](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/qoder-agent-workbench-20261202.svg)

QBot 与 Forge 能力以 Qoder 公告为准；Forge 仍为 beta，风险决策与最终合并由用户处理。

Qoder 于 12 月 2 日发布 0.6.1，将 Coding 与 General 两种工作模式合并为统一工作区，并把 Git 和 Worktree 入口放在相关操作旁，新增可自定义侧栏，按父会话归组嵌套任务。官方同期公布 QBot 与 Forge：QBot 可在云端持续处理目标型任务，Forge 则从目标和验收要求出发拆分工作并协调子任务。

Qoder 表示，若任务需要本地工作区，QBot 可转交给已授权且在线的设备；Forge beta 允许为子任务选择模型，并会复核结果、修复部分明确问题。涉及风险的决定仍需用户确认，是否接受、验证和合并也由用户决定。官方还称订阅用户可获 1,000 试用积分；这些能力目前依据产品公告，不能视为独立评测结果。

分类：产品；状态：Qoder 0.6.1 已发布；Forge 为 beta；原文日期：2026-12-02。

来源：[Qoder 官方论坛](https://forum.qoder.com/t/introducing-qbot-your-24-7-ai-team)
来源：[Qoder 官方论坛](https://forum.qoder.com/t/qoder-0-6-1-only-one-qoder-no-more-mode-picking/14467)
来源：[Qoder 官方论坛](https://forum.qoder.com/t/introducing-qoder-forge-from-agentic-coding-to-agentic-delivery/14471)

## 2. ServiceNow 将 EVA-Bench 语音评测扩展至九种语言

![语音代理基准扩展到九种语言。场景：213 个，企业语音任务；语言：9 种，英语及八种新增语言；系统：6 套，语音代理系统；领域：3 类，企业业务任务](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/servicenow-eva-multilingual-20261202.svg)

ServiceNow AI 对六套语音代理的基准评测；分数变化为厂商报告结果。

ServiceNow AI 于 12 月 2 日公布多语言版 EVA-Bench，将企业语音代理基准扩展到九种语言、213 个场景和三类业务领域，并评测六套语音代理系统。新增语言包括法语、西班牙语、意大利语、德语、荷兰语、日语、韩语和印地语，与英语一同纳入测试。

按 ServiceNow 的评测结果，六套系统在其余八种语言中的得分都低于英语；平均 pass@1 分数在 EVA-A 上低 17 个百分点，在 EVA-X 上低 11 个百分点。该基准聚焦企业语音任务里的语言切换、数字与字母歧义，以及语法和正式程度差异，结果反映这组基准和模型的表现，不代表所有现实部署。

分类：研究；状态：基准与评测报告已发布；原文日期：2026-12-02。

来源：[ServiceNow AI](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual)

## 3. OpenAI 将 Dots 扩展至全球 ChatGPT 付费计划

![覆盖计划与功能上线节奏。计划覆盖：Plus / Pro / Business / Enterprise，公告称全球开放；企业工作区：默认启用，Enterprise 工作区；移动端：分阶段推出，Plus、Pro、Business 用户；新增地区：EEA、英国、瑞士，纳入此次全球扩展](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-dots-global-20261202.svg)

按 OpenAI 公告整理；具体功能受计划、地区和分阶段推出安排影响。

OpenAI 于 12 月 2 日宣布，ChatGPT Dots 面向全球 Plus、Pro、Business 和 Enterprise 用户开放，英国、欧洲经济区及瑞士也纳入此次扩展。Dots 可接续涉及已连接应用的任务；OpenAI 表示，Enterprise 工作区默认启用，移动端体验正逐步向 Plus、Pro 和 Business 用户推出。

功能可用范围仍随计划和地区而异：OpenAI 说明，涉及购买的任务需要用户批准，Wallet 当时仅向美国的 Plus 与 Pro 用户提供；Enterprise 可免费使用至 2027 年 1 月 13 日，1 月 14 日起开始计费。此次公告扩大了服务覆盖范围，不代表每项 Dots 功能同时向所有用户上线。

分类：产品；状态：已宣布全球扩展；部分功能分阶段推出；原文日期：2026-12-02。

来源：[OpenAI](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)
来源：[OpenAI Community](https://community.openai.com/t/dots-are-going-global-available-in-plus-pro-business-and-enterprise-worldwide/1424021)

## 4. Meta 为 Facebook Dating 加入 Instagram 照片与 AI 助手

![资料连接与 AI 助手控制。照片来源：连接 Instagram，用户选择是否分享网格；兴趣建议：参考平台活动，用户可选择加入资料；资料引导：AI 问答，助手帮助整理交友资料；记忆控制：设置中查看或删除，语音对话仍为后续计划](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/meta-dating-assistant-instagram-20261202.svg)

照片网格由用户选择；问答引导已开始推出，语音对话仍为计划功能。

Meta 于 12 月 2 日为 Facebook Dating 增加 Instagram 照片连接和 AI 助手。用户可将 Instagram 照片加入交友资料，也可以选择分享照片网格；系统还会根据 Facebook 与 Instagram 活动提出兴趣建议，供用户用于资料。

Meta 表示，Dating 助手已开始提供问答式资料引导，语音对话功能计划稍后推出。助手现有长期记忆可在 Dating 设置中查看和删除；照片网格是否展示由用户另行选择。Facebook Dating 继续作为 Facebook 内的免费功能提供，具体覆盖范围取决于服务已开放的国家和地区。

分类：产品；状态：问答助手与照片连接推出；语音功能待上线；原文日期：2026-12-02。

来源：[Meta](https://about.fb.com/news/2026/12/build-your-facebook-dating-profile-with-instagram/)

**历史归档**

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
