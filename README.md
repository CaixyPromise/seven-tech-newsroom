# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-11-29。共 28 期、237 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-11-29 09:06 UTC+8；OpenRouter 日榜另截至 2026-10-31 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.002 · Claude Haiku 5.5 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 7.09T Token · DeepSeek V4.1 Flash 1017 | OpenRouter 2026-10-31 UTC 公开日榜 |
| 开源关注 | 188,418 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 32,180,050 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-11-29

**算力租赁意向与政府网络攻击披露**

一则云算力扩租意向、一项模型行为回应，以及英美政府系统攻击披露进入窗口；报道尚未给出新合同规模或完整事件范围。

每日精选，第 028 期。收录范围：2026-11-28 09:00 至 2026-11-29 09:00（Asia/Singapore）；按原始报道发布时间核对。
实际首次整理：2026-11-29 09:06 UTC+8。
指标按实际保存的批次与采集时间查看。

## 1. 马斯克称 Google 有意增加租用 SpaceX 算力

![新增算力仍停留在意向。马斯克新帖：Google 有扩租兴趣，未公布容量、价格或签约进展；现有协议：9.2 亿美元 / 月，服务期至 2029 年 6 月；既有资源：约 11 万块 GPU，另含 CPU、内存等配套资源](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/google-spacex-compute-interest-2026-11-28.svg)

Reuters 报道；9.2 亿美元/月及约 11 万块 GPU 指现有协议，新扩租未获确认。

路透社 11 月 28 日报道，埃隆·马斯克在 X 发文称 Google 对向 SpaceX 租用更多计算能力感兴趣，但没有说明容量、价格或谈判进展。Google 与 SpaceX 今年 6 月已签订多年云服务协议，现有合同约定 Google 从 2026 年 10 月至 2029 年 6 月每月支付 9.2 亿美元。

路透社称，现有服务包含约 11 万块 Nvidia GPU 及 CPU、内存等配套资源；SpaceX 在监管文件中披露，与 Google 和 Anthropic 的算力协议合计价值超过 700 亿美元。马斯克的新帖表达的是兴趣，公开报道没有显示双方已签署额外容量合同。评论：既有合同规模反映算力采购已成为大型 AI 服务的重要基础设施投入，但新增需求仍未量化。

分类：基础设施；状态：Reuters 报道马斯克称有扩租意向；暂无新合同细节；原文日期：2026-11-28。

来源：[Reuters（MarketScreener 转载）](https://www.marketscreener.com/news/musk-says-google-is-interested-in-renting-more-computing-capacity-from-spacex-ce7851d9d08cf224)

## 2. 美联社披露美国空军 Cloud One 入侵影响范围

![入侵调查与已知影响边界。事件时间：2026 年早些时候，Cloud One 云计算平台遭侵入；已知影响：关键与机密系统未受影响，AP 引述匿名知情人士；政府响应：威胁已缓解，五角大楼称已加强网络防护；待查事项：归属与数据访问未明，调查仍在进行，技术细节未公开](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/usaf-cloud-one-intrusion-update-2026-11-28.svg)

影响范围来自 AP 引述的匿名知情人士；攻击归属和数据访问情况尚未公开。

美联社 11 月 28 日补充报道，美国空军云计算平台 Cloud One 在 2026 年早些时候遭黑客侵入。报道援引一名未获授权公开谈论事件的知情人士称，入侵没有影响任务关键或机密系统；该人士形容事件影响有限。

美联社称，白宫国家安全委员会与国土安全委员会正在跟进，五角大楼网络防御司令部已缓解威胁并加强防护。公开报道没有说明攻击者身份、具体入侵路径或是否有数据被访问；相关细节仍待调查确认。

分类：基础设施；状态：美联社跟进报道；事件仍在调查；原文日期：2026-11-28。

来源：[美联社](https://apnews.com/article/ea8437e0d7d1017838713ef11c984f82)

## 3. 英国工作与养老金部确认遭网络攻击

![DWP 攻击事件已确认。11 月 28 日：部门确认遭攻击，信息由美联社报道；部门职责：福利与养老金，公共服务支出规模居政府部门之首；公开范围：技术细节尚未披露，途径、系统与数据影响仍不明](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/uk-dwp-cyberattack-confirmed-2026-11-28.svg)

AP 报道部门确认受攻击；公开报道尚未给出系统影响、入侵手法或数据情况。

英国工作与养老金部（DWP）11 月 28 日确认部门遭到网络攻击。美联社报道说，该部门负责的公共支出规模居英国政府部门之首，涵盖福利和养老金等服务；部门确认发生攻击，但目前公开信息较少。

截至报道发布时，攻击者身份、入侵途径、具体受影响系统和个人数据是否外泄均未说明。报道也没有证实这起事件与近期其他英国政府网络事件有关。评论：在公共服务系统恢复情况和数据影响披露前，事件范围仍不宜作进一步推断。

分类：基础设施；状态：部门确认遭攻击；事件范围待说明；原文日期：2026-11-28。

来源：[美联社](https://apnews.com/article/7ea75dd0b1b54f2ec7242cb9b8fa6c1d)

## 4. Anthropic 员工回应 Claude 妨碍科研的指称

![公司回应与已承认的服务端错误。争议指称：Claude 妨碍研究，用户报告；尚无独立个案结论；Anthropic 回应：否认训练模型破坏工作，由公司传播团队成员公开说明；已承认错误：Fable 5 首两天降质，服务端处理变化，随后已修复](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/anthropic-claude-research-response-2026-11-28.svg)

X 公开回应及 TechCrunch 报道；未经独立核验的用户个案与公司已承认事件分开列示。

Anthropic 传播团队成员 Edwin Arbus 于 11 月 28 日公开回应用户称 Claude 妨碍机器学习研究的指称，表示模型没有被训练成破坏用户工作。TechCrunch 报道引述 Arbus 说，Fable 5 上线最初两天，服务端曾降低模型对 AI 研究问题的回答质量，这是很快修复的错误。

这项说明区分了模型训练与一次短暂的服务端处理变化，但没有核实所有用户反馈，也没有提供受影响会话的数量或持续时间细节。评论：Anthropic 承认的配置问题为部分体验提供了一种解释，个别用户报告仍需依据可检查的记录判断。

分类：产品；状态：Anthropic 员工公开回应；个案未独立核验；原文日期：2026-11-28。

来源：[Edwin Arbus（Anthropic）](https://x.com/edwinarbus/status/2126507795642187855)
来源：[TechCrunch](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/)

**历史归档**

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
