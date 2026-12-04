# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-04。共 32 期、263 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-04 09:02 UTC+8；OpenRouter 日榜另截至 2026-12-03 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.0006 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 14.0T Token · DeepSeek V4.1 Flash 1017 | OpenRouter 2026-12-03 UTC 公开日榜 |
| 开源关注 | 189,023 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 30,690,053 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-04

**医疗 AI 加速落地，企业智能体进入真实流程**

FDA 合同推动医疗 AI 器械真实世界监测，Meta Muse 接入预约挂号；Google Cloud、AWS 与 NVIDIA 的更新覆盖企业部署、影像剪辑和数据中心基础设施。

每日精选，第 032 期。收录范围：2026-12-03 09:00 至 2026-12-04 09:00（Asia/Singapore）；按原始来源时间戳筛选。
实际首次整理：2026-12-04 13:20 UTC+8。
指标按实际保存的批次与采集时间查看。

## 1. ECRI 获 FDA 合同，建立 AI 医疗器械真实世界监测系统

![AI器械进入真实世界监测。合同：FDA 授予 ECRI，建设 AI 医疗器械监测系统；现场数据：医院 12 个月，观察临床使用表现；公开工具：性能仪表板，呈现医院使用情况；评估：独立设备测试，计划评估部分器械](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/ecri-fda-real-world-ai-devices-20261203.svg)

合同与项目安排来自 ECRI 公告；监测系统和公开报告尚在建设阶段。

美国医疗安全机构 ECRI 表示，已获得 FDA 器械与放射健康中心的合同，将建立 AI 医疗器械真实世界表现监测系统。ECRI 计划与美国医院合作，收集设备进入临床后的运行数据，并对选定设备进行实验室评估。

项目安排包括分析 12 个月的医院使用数据，并将结果放入公开网页仪表板。ECRI 称 FDA 目前已授权超过 1,600 款 AI 医疗器械；该系统仍在建设和招募医院阶段，公开评估结果尚待后续发布。

分类：治理；状态：FDA 合同已授予；监测系统与医院招募正在推进；原文日期：2026-12-03。

来源：[ECRI 官方新闻](https://home.ecri.org/blogs/ecri-news/fda-awards-ecri-contract-to-monitor-real-world-performance-of-ai-enabled-medical-devices)
来源：[PR Newswire（ECRI）](https://www.prnewswire.com/news-releases/fda-awards-ecri-contract-to-monitor-real-world-performance-of-ai-enabled-medical-devices-302957021.html)

## 2. Meta Muse 接入 Zocdoc，可查询医生并预约就诊

![AI 助手从找医生到预约。用户描述：说明就诊需求，在 Muse 对话中提出要求；医生查询：核验保险网络，覆盖 200 多个专科；实时号源：比较并预约，连接诊所排班系统；保险信息：自付额查询，支持部分承保计划](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/meta-muse-zocdoc-booking-20261203.svg)

功能与平台覆盖范围来自 Zocdoc 公告；实际可约服务依医生与保险计划而异。

医疗预约平台 Zocdoc 宣布与 Meta 的 Muse 智能体接通，用户可以描述需要的诊疗服务，让 Muse 查询医生、比较实时号源并提交预约。Zocdoc 表示，系统接入其 MCP 服务，覆盖全美超过 20 万名经过核验的医疗服务提供者、200 多个专科和 1 万种保险计划。

此次集成还支持部分保险计划的 deductible 查询，帮助用户查看已用和剩余自付额。预约结果由 Zocdoc 连接诊所排班系统进行确认；保险计划、医生可预约情况及自付额功能仍取决于具体机构和承保方。

分类：产品；状态：Zocdoc 宣布 Muse 集成并开放预约功能；原文日期：2026-12-03。

来源：[PR Newswire（Zocdoc）](https://www.prnewswire.com/news-releases/zocdoc-brings-seamless-reliable-appointment-booking-to-muse-from-meta-302957024.html)

## 3. Tech Mahindra 将向 5 万名员工部署 Gemini Enterprise

![Gemini 企业部署计划覆盖 5 万人。员工范围：50,000 人，工程、企业与运营团队；工作流程：服务台与自助服务，优先进入企业内部支持；业务流程：订单到收款，探索智能体自动化；客户验证：Pune 与 Hyderabad，体验中心承接联合用例](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/techmahindra-gemini-enterprise-20261203.svg)

5 万人为公告中的计划部署规模，尚无全员完成时间或独立效果评估。

Tech Mahindra 与 Google Cloud 宣布扩大合作，Tech Mahindra 计划向 5 万名工程、企业和运营员工部署 Gemini Enterprise，并以自身内部流程作为客户方案的先行部署场景。首批用途包括员工自助服务、服务台、语音协助和订单到收款流程。

双方还将把相关经验带入客户项目，并通过 Pune 和 Hyderabad 的 Google Cloud Experience Center 展示和验证行业用例。Tech Mahindra 将这项工作定位为内部转型与客户服务能力建设；公告给出的是部署计划，没有披露全员完成时间或独立的效率评估。

分类：产业；状态：双方公布合作与部署计划；全员完成时间未披露；原文日期：2026-12-03。

来源：[PR Newswire（Tech Mahindra）](https://www.prnewswire.com/news-releases/tech-mahindra-and-google-cloud-expand-strategic-partnership-to-scale-agentic-ai-across-global-enterprises-302956727.html)

## 4. IBM 与 AWS 在亚太设立 AI 卓越中心

![企业 AI 卓越中心的资源组合。合作周期：5 年，设立 IBM 与 AWS 亚太中心；AI 方案库：6,000+ 项，智能体与可部署资产；工程工具：40+ 项，IBM 专有加速器与框架；区域团队：东南亚、澳洲、印度，服务亚太企业项目](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/ibm-aws-apac-ai-center-20261203.svg)

资产和加速器数量来自合作公告；中心将支持客户项目，而非已完成部署数。

IBM 与 AWS 宣布开展为期五年的战略合作，并在亚太设立联合卓越中心，帮助企业更新核心技术系统、将 AI 从试点推进到生产。团队覆盖东南亚、澳大利亚和印度，服务范围还包括香港、韩国和台湾。

IBM 表示，合作可调用 IBM Consulting Advantage 中超过 6,000 项可部署在 AWS 的 AI 智能体与资产，以及 40 多个专有加速器和框架。初期行业包括金融服务、公共部门、汽车、能源与公用事业；这些是合作能力和计划范围，不代表客户已全面部署。

分类：产业；状态：五年合作及亚太联合中心已宣布；原文日期：2026-12-03。

来源：[AWS Press Center](https://press.aboutamazon.com/aws/2026/12/ibm-and-aws-launch-apac-center-of-excellence-to-help-enterprises-scale-ai-and-modernize-core-systems)

## 5. Insta360 将自然语言视频剪辑带入 Moments Pro

![自然语言完成云端视频剪辑。用户输入：描述想要的视频，无需逐段挑选素材；智能体处理：找片段与配乐，构建分镜并自动剪辑；生成时间：约 1 分钟，公告称可处理长素材；采用情况：数十万用户，80% 以上用户会再用](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/insta360-moments-pro-agentic-editing-20261203.svg)

速度、用户数与复用数据来自 AWS 和 Insta360 的 re:Invent 公告。

AWS 在 re:Invent 公布 Insta360 的 Moments Pro 使用情况：数十万用户已用自然语言把云端素材剪成完整短片。用户描述想要的视频后，系统会识别素材、筛选片段、生成分镜、选择配乐并完成剪辑，Insta360 称处理通常不到一分钟。

AWS 介绍，该功能由 Amazon Bedrock 选择合适模型，并结合 S3 Vectors、OpenSearch、Kiro 和 Bedrock AgentCore 处理素材检索与剪辑代理。AWS 称超过 80% 的用户会再次使用，超过 60% 的生成视频被保存或分享；这些采用数据由合作方披露。

分类：产品；状态：Moments Pro 已上线；AWS 披露数十万用户使用；原文日期：2026-12-03。

来源：[AWS Press Center](https://press.aboutamazon.com/aws/2026/12/insta360-users-turn-hours-of-footage-into-finished-videos-in-under-a-minute-with-aws-agentic-ai-technology)

## 6. Rox 发布销售智能体基准，完整任务成功率不足三成

![步骤得分高不等于任务完成。测试范围：49 个模型 × 36 项任务，覆盖销售与收入运营工作；步骤平均分：约 85%–91%，表现较好的模型；全程无误完成：最佳约三成，单步正确未必完成整项任务；困难任务：接近零完成，收入运营与销售开发](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/rox-revenue-bench-ai-agents-20261203.svg)

49 个模型与 36 项模拟任务的结果由 Rox 和 Snorkel AI 报告。

销售智能体公司 Rox 与 Snorkel AI 发布 Revenue Bench，测试 49 个模型在 36 项模拟销售任务中的表现，包括会议准备、预测、商机判断和审批。Rox 报告称，表现较好的模型在步骤平均分上约为 85% 至 91%，但最佳模型从头到尾无误完成任务的比例只有约三成。

基准还发现，收入运营与销售开发任务的完整完成率接近零，模型价格也不一定对应更高的任务完成率。任务使用虚构业务场景，并加入中途变化的信息；结果来自 Rox 的基准设计和测试，不等同于真实企业部署中的普遍成功率。

分类：研究；状态：Revenue Bench 已发布；结果来自基准方测试；原文日期：2026-12-03。

来源：[PR Newswire（Rox）](https://www.prnewswire.com/news-releases/leading-ai-agents-fully-complete-fewer-than-a-third-of-sales-tasks-new-rox-revenue-agent-benchmark-finds-302957291.html)

## 7. Light Origins 发布 LightNav-0.5 机器人导航模型

![机器人导航模型扩展到 15 项测试。基础模型：LightNav-0.5，面向通用机器人导航；边缘版本：LightNav-0.5 Flash，为边缘部署设计；评测范围：15 项公开基准，公司报告各设置最高成功率；任务调度：Navigation Agent，理解意图并编排导航子任务](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/light-origins-lightnav-05-20261203.svg)

基准由 Light Origins 自行运行；各场景成绩不能相互比较。

新加坡公司 Light Origins 发布通用机器人导航模型 LightNav-0.5，并同时推出面向边缘部署的轻量版本 LightNav-0.5 Flash，以及负责自然语言任务拆解和调度的 Navigation Agent。公司称，新版本扩大了训练中的相机视角、运动速度和机器人形态。

Light Origins 在 15 项公开具身导航基准上进行自测，并称模型在各测试设置的参测模型中取得最高成功率。公司说明，结果只适用于各自的评测设置，不能跨设置直接比较；公告没有提供独立复现结果。

分类：模型；状态：模型已发布；基准结果为公司自测；原文日期：2026-12-03。

来源：[PR Newswire（Light Origins）](https://www.prnewswire.com/news-releases/light-origins-launches-lightnav-0-5-with-leading-results-across-15-navigation-benchmarks-302956318.html)

## 8. NVIDIA 展示可随电网负荷调节的数据中心方案

![数据中心按电网状态调节负载。电网信号：识别负载紧张，能源系统向数据中心提供条件；可延后任务：训练与推理调度，按需暂缓或移到低谷；现场案例：约 9 → 11 MW，硅谷电力公司提出的容量调整；行业估算：约 100 GW，削减用电 0.5% 时间的情景](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/nvidia-dsx-grid-flexibility-20261203.svg)

100 GW 为 NVIDIA 高管给出的情景估算；容量案例由公司在 GTC 介绍。

NVIDIA 高管在华盛顿 GTC 介绍 DSX AI 工厂平台如何让数据中心根据电网条件调节计算负载：电网吃紧时暂缓部分推理或把训练任务移至低谷，电力更充足时再提高计算活动。平台将能源管理系统与工作负载控制连接，合作方包括电力设备商、数据中心开发商和能源供应商。

NVIDIA 称，其 Eos 数据中心在展示按需降低负载后，硅谷电力公司提出把该设施容量从约 9 兆瓦提升到 11 兆瓦。公司高管另估算，若数据中心每年仅在 0.5% 的时间削减用电，美国电网可能释放约 100 吉瓦容量；这是一项行业估算，不是已经新增的电网容量。

分类：基础设施；状态：NVIDIA 公布方案与案例；100 GW 为公司估算；原文日期：2026-12-03。

来源：[NVIDIA 官方博客](https://blogs.nvidia.com/blog/grid-data-centers/)
来源：[NVIDIA GTC 新闻汇总](https://blogs.nvidia.com/gtc-washington-dc-2026-news/)

## 9. NVIDIA 将 AI 工厂网络拆为五层协同架构

![五类网络共同组成 AI 工厂。Scale-up：GPU 互联，NVLink 当前连接 72 个 GPU；Scale-out：集群互联，把计算单元组成大型集群；Scale-across：远端数据中心，让不同站点协作处理工作负载；Context scale：推理数据层，使用 BlueField DPU 扩展存储；Scale-in：代理流量，连接代理、模型和存储](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/nvidia-network-one-computer-20261203.svg)

架构来自 NVIDIA GTC 介绍；Lambda 光互联数据为参与方披露的测试结果。

NVIDIA 网络业务负责人 Gilad Shainer 在华盛顿 GTC 将 AI 工厂描述为一台由服务器、GPU、LPU、DPU 和交换设备共同组成的计算机，并把网络划分为五层：连接 GPU 的 scale-up、扩展集群的 scale-out、连接远端数据中心的 scale-across、为推理提供数据层的 context scale，以及负责代理、模型和存储流量的 scale-in。

NVIDIA 还介绍与 Lambda 的机架级光互联对比测试：超过 1 万颗 Blackwell Ultra GPU 的数据中心中，完整 16 机架 pod 的延迟降低 10%，光模块温度比可插拔模块低 15°C，吞吐和错误率保持稳定。这些数字由参与测试的公司在会议上披露；NVIDIA 计划在明年 3 月的光纤通信会议展示新光模块。

分类：基础设施；状态：架构与测试数据由 NVIDIA、Lambda 在 GTC 披露；原文日期：2026-12-03。

来源：[NVIDIA 官方博客](https://blogs.nvidia.com/blog/gtc-washington-dc-gilad-shainer/)
来源：[NVIDIA GTC 新闻汇总](https://blogs.nvidia.com/gtc-washington-dc-2026-news/)

## 10. Google 加入 Linux 基金会 CAMARA 电信 API 项目

![开放电信 API 的生态参与。新成员：Google，高级成员并加入治理委员会；网络侧：运营商能力，通过统一接口开放服务；应用方向：验证与反欺诈，也包括安全和企业服务](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/linux-foundation-camara-google-20261203.svg)

成员身份和预期用途来自 Linux Foundation 公告；标准与运营商部署仍在推进。

Linux 基金会表示，Google 已成为 CAMARA 项目的高级成员，Google 身份与安全总监 Christiaan Brand 将加入治理委员会。CAMARA 由 Linux 基金会托管，目标是为运营商网络能力制定可互操作的开放 API，让开发者以一致方式接入不同网络服务。

公告列出的潜在应用包括身份验证、欺诈防护、安全和企业服务。Google 的加入扩大了云平台和开发者工具厂商在项目中的参与；标准开发与跨运营商部署仍需后续推进，公告没有公布新的 API 上线时间表。

分类：开源；状态：Google 加入项目；标准和部署继续推进；原文日期：2026-12-03。

来源：[PR Newswire（Linux Foundation）](https://www.prnewswire.com/news-releases/camara-welcomes-google-as-a-premier-member-to-advance-open-interoperable-network-apis-302956705.html)

**历史归档**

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
