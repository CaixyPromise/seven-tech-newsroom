# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-20。共 40 期、306 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-20 09:16 UTC+8；OpenRouter 日榜另截至 2026-12-19 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.001568 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 13.2T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 2026-12-19 UTC 公开日榜 |
| 开源关注 | 190,774 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 29,393,240 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-20

**开放模型、多模态产品与代理研究更新**

本期整理 12 月 11 日 09:00 以来可核实的 AI 与科技进展，覆盖开放模型、多模态产品、代理研究和安全评估；厂商测试及尚在预览阶段的功能均按原始口径标注。

每日精选，第 040 期。收录范围：2026-12-11 09:00 至 2026-12-20 09:00（Asia/Singapore）；按原始来源日期核实，日期型消息不推定具体时刻。
实际首次整理：2026-12-20 09:17 UTC+8。
指标按实际保存的批次与采集时间查看。

## 1. Aleph Alpha 发布面向研究的 Bienenelfe-Mini

![一款面向研究的小型 MoE。总参数：11.9B，混合专家模型；每 token 激活：0.65B，模型卡列出的参数量；许可与用途：Apache 2.0，研究实验用途，不建议生产部署](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/aleph-alpha-bienenelfe-mini-release-20261212.svg)

参数、许可与用途来自 Aleph Alpha 模型卡；不面向生产部署。

Aleph Alpha 于 12 月 12 日发布 Bienenelfe-Mini 的后训练版本。这是一款面向英语和德语的混合专家模型，总参数为 119 亿，每个 token 激活 6.5 亿参数；模型权重以 Apache 2.0 许可公开。

公司把它定位为可在较有限算力上研究和微调的 MoE 模型，并明确表示不适合整合进生产 AI 系统。模型卡列出的原生上下文为 262,144 个 token，也允许扩展至 1,048,576 个 token，但复杂任务超过原生长度时质量可能下降。

分类：开源；状态：权重已公开；官方限定研究用途；原文日期：2026-12-12。

来源：[Hugging Face / Aleph Alpha](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini)
来源：[Aleph Alpha](https://aleph-alpha.com/en/model-documentation/)

## 2. Anthropic 披露内部代理团队规模研究

![代理规模与任务时长估算。10 月同时运行：约 43,000 个代理，平台内部统计；员工约 5,300 人；长任务输出占比：约 4% → 70%，3 月至 10 月，耗时由模型估计；十人以上团队：约 72%，10 月代理团队内部占比](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/anthropic-scaling-agents-report-20261215.svg)

公司披露的 2026 年内部数据；工作时长由 Claude 估算。

Anthropic 于 12 月 15 日发布一项对内部代理使用情况的研究。公司称，截至 2026 年 10 月，其最常用平台约有 43,000 个代理同时运行，员工约 5,300 人；约 72% 的代理在十人以上团队中工作。

公司抽样后让 Claude 估计每段任务若由人完成所需时间，估算至少一周的工作占代理输出 token 比例从 3 月约 4%升至 10 月约 70%。Anthropic 也指出，代理数量、工作量和合并代码增加本身不能证明生产力等比例提高，模型估算与内部样本均有局限。

分类：研究；状态：公司内部研究发布；原文日期：2026-12-15。

来源：[Anthropic Institute](https://www.anthropic.com/institute/scaling-agents)

## 3. OpenAI 报告模型辅助评估 NGINX 漏洞利用性

![从测试披露到漏洞修复。12 月 15 日：研究发布，OpenAI 披露动态利用测试；测试结果：每次试验成功，GPT-6 Cyber；仅指公司所述环境；NGINX 修复：1.31.9 / 1.30.7，CVE-2026-123007 对应版本](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-dynamic-weird-machine-nginx-20261215.svg)

利用测试结果由 OpenAI 报告；部署方应核对并升级至对应修复版本。

OpenAI 于 12 月 15 日公布一项针对 NGINX HTTP/2 漏洞的安全研究。公司称，在其高负载测试环境中，GPT-6 Cyber 可根据运行时目标状态调整后续操作，并在每次试验中执行成功；同条件下的固定利用脚本则每次都停止。

OpenAI 将该问题编号为 CVE-2026-123007，并称已协助研究人员联系 F5/NGINX；NGINX Open Source 1.31.9 与 1.30.7 已提供修复。测试结果来自 OpenAI 的实验，不代表所有部署环境都会出现相同结果，维护者仍建议升级到对应修复版本。

分类：研究；状态：研究披露；NGINX 修复版本已发布；原文日期：2026-12-15。

来源：[OpenAI](https://openai.com/index/dynamic-weird-machine-programming/)

## 4. Anthropic 将美国生产率增幅估计为每年 0.3 至 1 个百分点

![AI 与美国劳动生产率估计。估计区间：0.3–1 个百分点/年，美国劳动生产率增长，自 2025 年起；较高 AI 暴露行业：增长更快，行业相关性不能单独证明因果；报告限制：归因不确定，利率、贸易等因素也可能影响](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/anthropic-economic-index-december-20261215.svg)

Anthropic 的谨慎估计；报告指出归因与测量仍有不确定性。

Anthropic 于 12 月 15 日发布 2026 年 12 月经济指数报告，讨论 AI 对美国劳动生产率的影响。研究团队综合行业数据、企业调查和员工问卷后，谨慎估计 AI 自 2025 年以来为美国劳动生产率年增长贡献约 0.3 至 1 个百分点。

报告同时指出，AI 暴露度较高行业的生产率增长更快，但利率、贸易等其他因素也可能影响结果，现有数据不足以把增长全部归因于 AI。员工问卷中，更多受 AI 影响职业的受访者自报生产力提升；这是受访者感受，不等同于直接测得的全经济增幅。

分类：研究；状态：研究报告发布；估计区间仍有不确定性；原文日期：2026-12-15。

来源：[Anthropic Economic Index](https://www.anthropic.com/research/economic-index-december-2026-report)

## 5. Meta 将 Muse 个人 AI 代理扩展至印度

![从需求到重要操作确认。用户提出需求：餐饮 / 购物 / 旅行，通过 iOS 或 WhatsApp 使用；Muse 协助：连接当地服务，具体范围取决于可用连接器；关键操作前：等待用户批准，例如发送邮件、购买或预订](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/meta-muse-india-availability-20261215.svg)

连接服务及批准环节按 Meta 对印度上线版本的说明整理。

Meta 于 12 月 15 日宣布个人 AI 代理 Muse 在印度上线。公司称，用户可通过 iOS 应用和 WhatsApp 使用它，并让它协助查找餐饮、购物、娱乐及旅行服务；Android 版本仍在后续计划中。

Muse 可连接部分当地品牌与服务。Meta 表示，在发送邮件、购买商品或完成预订等重要操作前，系统会展示拟执行内容并等待用户批准。该产品的服务范围和连接器以当地上线名单为准，Meta 将其描述为个人代理的产品定位属于厂商表述。

分类：产品；状态：印度上线；Android 版本尚未推出；原文日期：2026-12-15。

来源：[Meta Newsroom](https://about.fb.com/news/2026/12/muse-is-now-in-india-and-connects-people-with-the-brands-they-love-and-use-daily/)
来源：[Meta Newsroom](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/)

## 6. Anthropic 与 Arm 推进代理控制实体设备的标准

![代理连接设备的三层进展。统一接口：Model Hardware Standard，让代理连接不同实体设备；设备边界：逐台设置安全限制，可涉及传感器、机器人和设备集群；当前状态：研究预览，合作方准备未来开源](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/anthropic-model-hardware-standard-arm-20261216.svg)

规范处研究预览；厂商列出的伙伴进展并非同一成熟阶段。

Anthropic 于 12 月 16 日公布与 Arm 和 HHMI Janelia Research Campus 推进 Model Hardware Standard（MHS）的进展。该规范希望让 AI 代理通过统一接口连接传感器、机器人等实体设备，并为每台设备设定安全限制。

Anthropic 称，Universal Robots 已使用 MHS 让代理编程协作机器人，AWS 正为 Strands Agents 增加支持；Infineon 正推进芯片兼容，NXP 和 Oracle 仍处于探索阶段。MHS 目前是研究预览，Anthropic 表示正与合作方准备未来开源，尚未宣布正式开放时间。

分类：基础设施；状态：研究预览；开源计划尚未完成；原文日期：2026-12-16。

来源：[Anthropic](https://www.anthropic.com/news/model-hardware-standard-arm)

## 7. Meta 为 Muse 推出 Image 2 与 Video 2

![图像编辑与多场景视频。Video 2 单段片长：最长 30 秒，音频与画面同步生成；长故事：多场景组合，可由单个请求生成并拼接片段；开发者接入：Model API / Muse Code，用于既有创作工作流；图像模型：Muse Image 2，生成与编辑图像](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/meta-muse-image-video-2-20261216.svg)

视频时长和接入方式据 Meta 发布说明。

Meta 于 12 月 16 日发布 Muse Image 2 和 Muse Video 2，并为 Muse、Meta AI 及部分旗下应用增加图像和视频创作功能。公司称，Video 2 可生成最长 30 秒、音画同步的片段，也可根据一次请求制作多场景长故事。

用户可提供参考图像或视频，要求延续角色与风格，并对指定画面关键帧提出修改。Meta 表示模型可通过 Meta Model API 和 Muse Code 供开发者使用；生成内容在 Muse 或 Meta AI 中带有 Content Seal 隐形标记，应用范围和功能仍以各地区上线情况为准。

分类：产品；状态：产品功能发布；各应用上线范围以地区为准；原文日期：2026-12-16。

来源：[Meta Newsroom](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/)

## 8. Anthropic 开放 Claude Conjectures 生物学候选目录

![从数据线索到实验验证。公开数据：基因组 / 蛋白质，代理团队分析公开资料；目录：数百项候选，提供线索与证据供研究者查看；资助项目：$120k + $100k 额度，每个获批项目；尚须实验验证](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/anthropic-claude-conjectures-catalog-20261217.svg)

目录列出候选假设；资助金额按 12 月 18 日更新说明。

Anthropic 于 12 月 17 日公布 Claude Conjectures，收录其研究团队用 Claude 代理分析公开基因组与蛋白质数据后筛出的数百项候选发现，并开放目录供研究人员检查证据。内容涉及遗传密码、基因和 RNA 等线索，发布时仍是待验证的研究假设。

公司邀请实验室申报后续研究。Anthropic 于 12 月 18 日更新资助说明：每个获批项目可获 12 万美元现金，另有 10 万美元 Claude 使用额度；研究者需自行设计并开展实验。资助与模型额度由厂商提供，候选假设是否成立仍须由实验结果判断。

分类：研究；状态：候选目录开放；实验验证尚待进行；原文日期：2026-12-17。

来源：[Anthropic](https://www.anthropic.com/conjectures)

## 9. Mistral 发布 5 Nano 与 5 Flash 开放权重预览版

![Nano 与 Flash 的参数和价格。Nano：95B / 6.7B 活跃，输入 $0.105、输出 $0.30 / 百万 token；Flash：422B / 24.1B 活跃，输入 $0.21、输出 $0.60 / 百万 token；上下文：1M token，两款模型均支持；当前为预览版](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/mistral-5-nano-flash-preview-20261217.svg)

公开权重采用 Mistral Ecosystem Open Weight 许可；数据据官方发布页。

Mistral 于 12 月 17 日发布 Mistral 5 Nano 和 Mistral 5 Flash 预览版。公司称，两款模型与 NVIDIA 通过 Nemotron Coalition 共同预训练，再由 Mistral 后训练；Nano 总参数 95B、每 token 激活约 6.7B，Flash 总参数 422B、激活约 24.1B。

两款权重已开放下载，也能通过 Mistral API 使用，均支持文字和图像输入及 100 万 token 上下文。预览 API 的输入价格分别为 Nano 每百万 token 0.105 美元、Flash 0.21 美元，输出分别为 0.30 美元和 0.60 美元；开放权重使用 Mistral Ecosystem Open Weight 许可，并非不受限制的 MIT 许可。

分类：模型；状态：开放权重预览版已发布；原文日期：2026-12-17。

来源：[Mistral](https://mistral.ai/news/mistral-5/)
来源：[Mistral Documentation](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview)

## 10. Google 推出 Gemini Helium 高吞吐模型

![Gemini Helium 的效率与接入。输出 token：少逾 40%，相较 Hydrogen；默认思考设置；代码成本：低 20–30%，Google 内部实时代码测试，中档思考；上下文：1M token，API 输入 $1.50、输出 $7.50 / 百万 token](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/google-gemini-helium-20261218.svg)

性能及成本对比来自 Google 自述测试；API 价格为公告标价。

Google 于 12 月 18 日推出 Gemini Helium，定位为面向高频工作流、编程和多步骤任务的模型。公司称，Helium 在默认思考设置下达到与 Hydrogen 相同的最高智能分数，同时少用逾 40% 输出 token；其内部实时代码测试估计，中档思考成本降低 20% 至 30%。

Google 表示 Helium 已进入 Gemini API、AI Studio、Gemini 应用及部分企业产品，提供 100 万 token 上下文；API 标价为每百万输入 token 1.50 美元、输出 7.50 美元。以上性能和成本比较由 Google 披露，外部独立验证及实际账单会随任务与设置变化。

分类：模型；状态：已推出；厂商测试数据；原文日期：2026-12-18。

来源：[Google Blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

## 11. OpenAI 为 GPT-Live-1.2 加入实时视频双工交互

![实时语音、视频与屏幕共享。输入：语音 + 摄像头，用户主动开启实时视频；并行交互：听 / 说 / 看，可边对话边分享手机屏幕；接入：移动端 + API，付费方案上线；快速动作可能漏看](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-gpt-live-1-2-video-20261218.svg)

功能范围和已知识别局限据 OpenAI 产品公告。

OpenAI 于 12 月 18 日发布 GPT-Live-1.2，扩展既有全双工语音架构，让模型能在对话中同时听取语音、回应并处理摄像头画面或手机屏幕共享。公司列举的用途包括逐步指导操作、解读路牌文字和协助排查设备问题。

OpenAI 表示，实时视频和屏幕共享已向 ChatGPT iOS、Android 上的 Plus、Pro、Business、Enterprise 用户开放，开发者也可通过 API 构建音视频代理。公司同时提醒，模型可能漏掉快速动作、误读小字，或错误判断操作步骤是否完成。

分类：产品；状态：产品功能上线；模型仍有视觉识别局限；原文日期：2026-12-18。

来源：[OpenAI](https://openai.com/index/introducing-gpt-live-1-2/)

## 12. OpenAI 调查研究人员对代理决策的理解程度

![代理决策增长与理解问卷。研究设计决策：增加 16 倍，4 月至 11 月；同期流量增加 8 倍；理解题样本：94 人 / 540 题，OpenAI 研究人员近期会话；最重要决策：51% 答对，随机作答基线为 33%](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-agent-research-oversight-20261218.svg)

数据来自 OpenAI 内部分析及研究人员问卷，不代表行业总体。

OpenAI 于 12 月 18 日发布一项关于代理参与 AI 研究的内部调查。公司分析 15 万个内部上下文窗口后称，Codex 作出的研究设计决策从 4 月到 11 月增加 16 倍，相关流量同期增加 8 倍；研究人员也会把部分实验设计和方法选择交由代理处理。

另有 94 名 OpenAI 研究人员回答 540 道关于近期 Codex 会话的理解题。在他们认为最重要的决策中，答对代理实际所作选择的比例为 51%，随机作答基线为 33%；整体答题者有 43% 曾表示不确定。该研究来自 OpenAI 内部样本，不能代表其他组织的监督效果。

分类：研究；状态：公司内部研究发布；原文日期：2026-12-18。

来源：[OpenAI](https://openai.com/index/human-oversight-of-ai-research/)

**历史归档**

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
