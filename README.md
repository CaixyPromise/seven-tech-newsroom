# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-07。共 35 期、281 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-07 09:08 UTC+8；OpenRouter 日榜另截至 2026-12-06 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.0006 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 6.83T Token · DeepSeek V4.1 Flash 1017 | OpenRouter 2026-12-06 UTC 公开日榜 |
| 开源关注 | 189,390 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 31,243,198 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-07

**AI加密研究治理升温，代理产品披露使用进展**

美国正讨论限制 AI 辅助密码研究；Perplexity披露工作代理首月数据，MiniMax公布H3生态规模。

每日精选，第 035 期。收录范围：2026-12-06 09:00 至 2026-12-07 09:00（Asia/Singapore）；收录 3 条已核实进展，未达日常目标数量但达到发布下限。
实际首次整理：2026-12-07 09:12 UTC+8。
指标按实际保存的批次与采集时间查看。

## 1. 美国讨论限制 AI 密码研究，NSA或先审阅重大进展

![NSA讨论中的研究限制方案。研究人员：安全许可，报道所述的可能要求；研究发现：NSA先行审阅，重大 AI 密码研究进展；商业使用：限制探查能力，提案可能限制用 AI 找算法弱点；政策状态：讨论中，正式形式与执行范围未定](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/us-ai-cryptography-research-restrictions-20261206.svg)

Reuters与Axios援引匿名人士报道；提案尚未确定为正式规则。

路透社 12 月 6 日报道，美国国家安全局正讨论进一步限制 AI 辅助密码研究的方案。两名知情人士称，提案可能要求业内研究人员取得政府安全许可、由 NSA 优先审阅重要发现，并限制商业用户借助 AI 探查密码算法弱点；路透指出，这些方案是否会成为正式要求、由谁执行仍未确定。

报道还称，Google、OpenAI 与 Anthropic 已应 NSA 请求暂停相关研究。Axios 同日另称，政府曾要求实验室暂停这方面的工作。两家媒体的消息均来自匿名人士，目前没有公开的正式规则文本；报道所述方案仍处讨论阶段。

分类：治理；状态：媒体报道讨论中的政策方案；原文日期：2026-12-06T19:54:00Z。

来源：[Reuters](https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/)
来源：[Axios](https://www.axios.com/2026/12/06/ai-encryption-nsa-slow-down-models)

## 2. Perplexity称Teammates首月完成逾百万次自动化

![工作代理首月披露数据。覆盖：13万名 Teammates，CEO 所述首月累计规模；企业组织：近7,000家，每周增长45%，公司披露；额度计费收入：贡献20%，相关收入每周增长64%](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/perplexity-teammates-first-month-milestone-20261206.svg)

采用与收入指标来自 CEO 的 X 帖子，尚无独立审计。

Perplexity 首席执行官 Aravind Srinivas 12 月 6 日在 X 发文称，工作代理 Teammates 上线约一个月后，已完成超过 100 万次自动化任务，涉及 13 万名 Teammates，近 7,000 家企业组织正在使用。Srinivas 还称，企业组织数每周增长 45%。

他表示，Teammates 已贡献 Perplexity 额度计费收入的 20%，该项收入每周增长 64%。这些数字来自公司首席执行官的自述，帖子没有披露相应的绝对收入、用户留存或需人工修改的任务比例。

分类：产品；状态：公司管理层披露首月数据；原文日期：2026-12-06T02:33:00Z。

来源：[Aravind Srinivas on X](https://x.com/AravSrinivas/status/2129403924558049744)

## 3. MiniMax称H3开源四个月下载量达2.05亿次

![H3开放权重四个月生态数据。累计下载：2.05亿次，开放权重约四个月；近30日速度：约26次/秒，公司公布的平均值；衍生仓库：1,893个，活动公布的生态统计；高校及实验室：超过100家，采用情况来自公司披露](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/minimax-h3-partnerday-downloads-20261206.svg)

下载、仓库及采用数量均为 MiniMax 在活动中的披露。

MiniMax 创始人兼 CEO 闫俊杰在 12 月 6 日的伙伴日公布，开源视频模型 H3 开放权重约四个月后累计下载量达到 2.05 亿次。新浪科技报道，闫俊杰还称，H3 近 30 天平均每秒约有 26 次下载，已衍生出 1,893 个仓库，并被全球超过 100 所高校和实验室采用。

这些数字是公司在活动中公布的生态统计；报道没有说明下载量按模型家族、仓库镜像还是其他口径去重，也没有提供活跃用户或生产部署比例，因此不能把下载次数直接视为实际使用人数。

分类：产业；状态：公司在伙伴日披露生态统计；原文日期：2026-12-06T14:16:00+08:00。

来源：[新浪科技](https://finance.sina.com.cn/tech/shenji/2026-12-06/doc-inkcemrr4074665.shtml)

**历史归档**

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
