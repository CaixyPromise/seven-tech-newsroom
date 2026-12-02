# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-02。共 30 期、249 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-02 09:05 UTC+8；OpenRouter 日榜另截至 2026-12-01 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.0006 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 13.5T Token · DeepSeek V4.1 Flash 1017 | OpenRouter 2026-12-01 UTC 公开日榜 |
| 开源关注 | 188,770 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 30,356,318 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-02

**AI 模型与基础设施集中更新，平台补充隐私和安全控制**

本期关注 StepFun 与 Amazon 的模型发布、AWS 芯片进展、OpenAI 与 AWS 合作，以及 Google 的 Android 和数据控制更新。

每日精选，第 030 期。收录范围：2026-12-01 09:00 至 2026-12-02 09:00（Asia/Singapore）；按原始来源可核实情况收录。
实际首次整理：2026-12-02 09:05 UTC+8。
指标按实际保存的批次与采集时间查看。

**指标更正**：此前本期 OpenRouter 用量榜截至 2026-10-31；现依据 OpenRouter 公开日榜更正至 2026-12-01，并保留更正前快照。（更正时间：2026-12-02T14:29:24+00:00）。

## 1. 阶跃星辰发布 Step 5，称推理效率较 Preview 版提升

![官方报告的基准提升。Step 5：40，Intelligence Index；Step 5 Preview：29，同一厂商报告](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/stepfun-step-5-release-20261201.svg)

StepFun 报告的 Intelligence Index；公司评测结果，非独立复测。

阶跃星辰于 12 月 1 日发布旗舰模型 Step 5，面向软件工程、专业知识工作和智能体任务，并称模型现已通过 StepFun API 提供。公司公布的评测中，Step 5 在 Artificial Analysis Intelligence Index 得分为 40，高于 Preview 版的 29；在 DeepSWE 上得分为 74.8%，Preview 版为 62.0%。

阶跃星辰还报告称，Step 5 在 DeepSWE 任务中的输出 Token 比 Preview 版少 45%，12 种编程智能体框架的平均通过率由 59.8% 升至 69.2%。这些数字来自公司发布的比较结果，涵盖其公开评测与内部测试；不同测试配置的成绩不宜直接等同于用户实际项目表现。

分类：模型；状态：已发布；API 可用；评测数据为厂商报告；原文日期：2026-12-01。

来源：[阶跃星辰](https://www.stepfun.com/step-5)

## 2. Amazon 推出开放权重模型 Ergo，聚焦编程与智能体工作

![模型定位与发布条件。任务方向：编程与智能体，企业软件工程工作流；权重：开放，可下载后自行运行或定制；托管服务：Amazon Bedrock，模型服务已列为 Active；最大输出：128K Token，AWS 模型卡参数](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/amazon-ergo-open-weights-20261201.svg)

模型性能数字来自 Amazon 发布页；开放权重可自行部署，Bedrock 为托管调用。

Amazon 于 12 月 1 日发布 Ergo，一款面向软件工程和智能体工作流的推理模型，并称其权重已开放。开发者可在自有硬件运行或用自有数据定制；Amazon Bedrock 文档也将模型列为可调用服务，支持文本输入和输出，最长输出为 128K Token。

在 Amazon 公布的 DeepSWE 测试中，Ergo 得分为 74.2%，列于 Kimi K3.1 Pro 之后；Amazon 的 AI SWE 内部测试则报告 65.4 分。部分对照数字来自独立公开榜单，其他结果由 Amazon 执行，测试设置和数据集并不完全相同。

分类：模型；状态：已发布；开放权重及 Bedrock 可用；评测多为厂商报告；原文日期：2026-12-01。

来源：[Amazon](https://www.aboutamazon.com/amazon-ergo)
来源：[AWS 文档](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)

## 3. Amazon 更新 Trainium 芯片路线，并公布推理加速方案

![芯片发布与后续计划。现在：Trainium3SR，有限预览；系统拆分预填充与解码；预览测试：2,200 Token/秒，Amazon 称 Ergo 的最高输出速度；2027 下半年：Trainium4，计划推出；目标 10 倍计算能力](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/amazon-trainium3sr-trainium4-20261201.svg)

Amazon 公布的规格和速度；Trainium3SR 为有限预览，Trainium4 尚未推出。

Amazon 于 12 月 1 日公布自研芯片更新：Trainium3SR 将 Trainium3 与一颗 SRAM 芯片组合，由前者处理提示预填充、后者承担逐 Token 解码；公司称该系统已进入有限预览。Amazon 以 Ergo 展示性能，称组合运行时最高可达每秒 2,200 个输出 Token，约为 Ergo 标准速度的五倍。

Amazon 同时表示 Trainium4 目标已从相对 Trainium3 的 6 倍计算能力提高至 10 倍，内存带宽目标为 5 倍，产品计划在 2027 年下半年推出。公告还包括六款 Graviton5 实例和 Nitro v7；其中 Trainium4 性能、能效与成本数字均为厂商当前估算或测试结果。

分类：基础设施；状态：Trainium3SR 有限预览；Trainium4 计划 2027 年下半年推出；原文日期：2026-12-01。

来源：[Amazon](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)

## 4. OpenAI 与 AWS 扩大合作，推出安全模型接入和联合工程支持

![企业安全合作的三部分。模型接入：Daybreak Red / Blue，Cyber、Sol 与 Luna 经 Bedrock 提供；客户额度：最高 $25M，单客户最高 $50,000；符合资格者；部署协作：联合工程团队，在客户自己的 AWS 环境工作](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-aws-enterprise-security-20261201.svg)

OpenAI 与 AWS 公布的计划；credits 有资格限制，GPT-6.2 Cyber 仍属后续安排。

OpenAI 与 AWS 于 12 月 1 日宣布扩大合作，将 OpenAI 的网络安全模型接入 Amazon Bedrock，并为符合条件的关键服务行业客户提供最高 2,500 万美元的 AWS 额度。符合条件的客户可获得 5 万美元额度，用于 Bedrock 上的指定 Daybreak 模型，额度有效期至 2027 年 3 月 31 日。

双方还将派驻工程团队，协助企业在自有 AWS 环境中部署 AI；OpenAI 表示，GPT‑6 Cyber 可经 Daybreak Red 使用，GPT‑6 Sol 和 GPT‑6 Luna 可经 Daybreak Blue 使用。部分能力仅适用于符合条件的 AWS 客户，新闻稿中的企业采用速度和产品效益属于公司陈述。

分类：产业；状态：已宣布；额度限符合资格的客户；GPT-6.2 Cyber 尚未推出；原文日期：2026-12-01。

来源：[OpenAI](https://openai.com/index/openai-aws-reinvent-2026/)

## 5. OpenAI 提议按能力门槛建立共享 AI 安全标准

![提案的两道安全门槛。原则一：动态能力上限，随安全与对齐把握调整；原则二：先证实防护，跨越后续能力门槛之前；评估方向：困惑度 + 其他测评，OpenAI 提议的共享参考指标](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openai-shared-ai-safety-standards-20261130.svg)

OpenAI 于 11 月 30 日发表的政策主张，尚未成为共同标准。

OpenAI 于 11 月 30 日发表文章，提出前沿 AI 公司应共同制定安全标准，并以能力门槛约束模型发展。文章提出两项原则：随着安全和对齐技术成熟，逐步调整超智能能力相对人类的上限；模型要跨越后续能力门槛前，先证明相应防护措施已到位。

OpenAI 还建议将困惑度与其他评估结合，用作衡量模型能力的参考，并称首个门槛可重点检查模型是否仍可监控。文章是 Sam Altman、Greg Brockman 与 OpenAI 的政策主张，不代表其他实验室已采纳；OpenAI 提到今年 9 月曾暂停最强模型的训练和评估以进行安全工作。

分类：治理；状态：公司政策提案；尚非行业标准；原文日期：2026-11-30。

来源：[OpenAI](https://openai.com/index/people-must-remain-in-control-of-the-future/)
来源：[OpenAI 新闻列表](https://openai.com/news/?display=list)

## 6. Google 将允许保留搜索记录，同时退出生成式 AI 训练

![搜索记录与训练用途分开控制。搜索记录：可继续开启，保留搜索服务历史与个性化；模型训练：可单独退出，适用于未来搜索服务活动；开放时间：未来数月，Google 计划全球逐步推出](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/google-search-history-training-control-20261130.svg)

Google 公布的未来活动设置；全球推出将在未来数月逐步进行。

Google 于 11 月 30 日宣布，将为 Search Services History 增加生成式 AI 训练控制项。用户可继续开启搜索服务历史，以保留个性化体验，同时选择不让未来在 Google 搜索、地图和购物等服务中的活动用于训练生成式 AI 模型。

新设置将在未来数月内全球逐步推出。Google 说明该选项针对未来活动；其公告没有表示关闭设置会撤回已用于训练的数据，也没有说用户必须关闭历史记录才能退出训练。

分类：产品；状态：已宣布；未来数月全球逐步推出；原文日期：2026-11-30。

来源：[Google](https://blog.google/products-and-platforms/products/search/search-services-history-controls/)
来源：[Google 搜索帮助](https://support.google.com/websearch/answer/18989250?hl=en)

## 7. Google 发布 Android 12 月更新，加入分享、无障碍与防护功能

![更新内容与开放范围。系统体验：色彩与 Auracast，语音广播目前为预览；设备防护：USB / Wi-Fi，Android 17 新增可选安全控制；Gemini：车载邮件摘要，Android Auto 支持地区可用；辅助与家庭：手语、Family Link，限部分机型或地区先行推出](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/android-december-updates-20261201.svg)

Google 公告；设备、地区及 rollout 阶段依功能而异。

Google 于 12 月 1 日公布 Android 12 月更新和 Android Drop。Android 17 更新增加更细的屏幕色彩控制、Auracast 语音广播预览、USB 防护及关闭不安全 Wi‑Fi 自动重连等选项；Google Photos 视频编辑、Gemini 在 Android Auto 中摘要邮件，以及新的家庭群组管理功能也开始推出。

功能开放范围并不一致：部分 Android 17 更新将在未来数月覆盖支持的手机和平板，家庭管理面板称为全球推出，Ask Family Link 先在美国以英语推出，部分车载功能要求 Android 11 及受支持地区。Google 还表示，Gboard 的手语转文字仅适用于部分 Motorola、Samsung 和 Pixel 手机。

分类：产品；状态：分阶段推出；设备和地区支持范围各异；原文日期：2026-12-01。

来源：[Google Android](https://blog.google/products-and-platforms/platforms/android/android-17-december-2026-release/)
来源：[Google Android](https://blog.google/products-and-platforms/platforms/android/android-drop-december-2026/)
来源：[Google Android Security](https://blog.google/security/new-android-security-features-dec-2026/)

**历史归档**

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
