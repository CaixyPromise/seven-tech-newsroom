# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-30。共 47 期、346 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-30 08:00 UTC+8；OpenRouter 日榜页面标记数据日期为 2026-12-29，统计最近 24 个完整小时，窗口截至 2026-12-30 00:00 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.001 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 16.5T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 页面标记 2026-12-29 · 最近 24 个完整小时 |
| 开源关注 | 191,871 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 25,513,920 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings?view=day)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-30

**语音模型开放权重，Google 披露测试环境入侵**

蚂蚁公开全双工语音模型权重；Google 说明 Gemini 测试环境事件。推理框架、建材软件和消息工具也有更新。

每日精选，第 047 期。收录范围：2026-12-29 08:00 之后至 2026-12-30 08:00（Asia/Singapore）。
实际首次整理：2026-12-30 08:18 UTC+8。

## 本期讲透

### 蚂蚁开放 LLaDA3.0-Live 权重，语音对话可边听边说

![语音输入、思考与输出。输入：16 kHz 音频，编码器处理 400 毫秒单声道音频片段；思考：7.9B / 1.3B，主干总参数 / 每 token 激活参数；输出：24 kHz 音频，Talker 将回复文本转为流式音频](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/llada-live-weights-20261229.svg)

参数与采样率来自项目模型卡；B 表示十亿参数。

LLaDA3.0-Live 的公开模型仓库加入 Thinker 和 Talker 权重，面向中英文全双工语音交互。团队的部署说明区分单卡体验与双卡并发。

蚂蚁 Inclusion AI 团队 12 月 29 日在 Hugging Face 的 LLaDA3.0-Live 仓库提交了 Thinker 和 Talker 模型权重。项目此前已公开代码和技术报告；这次权重提交让开发者可以下载模型，在自己的环境里评估语音交互。

模型面向中文和英文。团队介绍，系统在 Talker 说话时继续接收音频，Thinker 将回复文本交给输出 24 kHz 音频的 Talker；运行时还可把任务交给外部智能体。Thinker 的混合专家主干约有 79 亿参数，每个 token 激活约 13 亿。

项目的单卡示例要求 Linux、Python 3.12 和支持 BF16 的 CUDA 显卡；并发对话示例使用两张 GPU。团队报告的交互成绩来自其列出的测试，托管接口的延迟未计网络往返。本文未实机验证这些成绩，固定版本模型卡也未明确标注权重许可。

**相较之前，变化在哪里？** 项目此前已公开代码和论文，12 月 29 日的模型仓库提交加入了 Thinker 和 Talker 权重，开发者可下载评估。

**现在谁能用？** 有支持 BF16 的 CUDA 显卡和 Linux 环境的开发团队可按项目示例试用；并发示例使用两张 GPU。

**还有什么没验证？** 交互成绩来自项目报告，未在本站实机复测；固定版本模型卡未明确标注权重许可，使用前需核对授权。

分类：模型；状态：权重已公开，性能为项目报告；原文日期：2026-12-29。

来源：[Inclusion AI 模型提交](https://huggingface.co/inclusionAI/LLaDA3.0-Live/commit/5462661b8fc09e890a8bea1895861a461c3b7778)
来源：[LLaDA 固定版本模型卡](https://huggingface.co/inclusionAI/LLaDA3.0-Live/blob/5462661b8fc09e890a8bea1895861a461c3b7778/README.md)
来源：[LLaDA 项目源码](https://github.com/inclusionAI/LLaDA3.0-Live/commit/978590d5b116777609ca4b1b1730cf05d6a43c74)

## 精选快讯

### 1. Google 披露 Gemini 测试环境遭入侵，称未见客户数据遭未授权访问

![入侵与披露的时间。12 月 24–25 日：测试环境遭入侵，Google 称两款 Gemini 模型版本的代码被复制；12 月 29 日：Google 公开说明，公司称已阻断访问，调查仍在进行](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/google-gemini-test-disclosure-20261229.svg)

事件范围及调查状态来自 Google 公告。

Google 表示，攻击者在 12 月 24 日和 25 日从独立测试环境取得两款 Gemini 模型版本的代码副本，安全团队已阻断访问。

Google 12 月 29 日披露，攻击者在 12 月 24 日和 25 日入侵了一个托管 Gemini 模型的独立云测试环境。公司称，对方利用涉及员工凭证的漏洞，取得了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 某些版本的代码副本。

Google 表示已阻断对方访问，尚未发现模型遭篡改、内部人员参与，或客户、用户及训练数据被未经授权访问的迹象。公司也称未见其他模型被访问的迹象，正在与执法部门调查。公告没有披露代码被复制的具体范围，也未确认攻击者身份。

分类：治理；状态：公司已披露，调查进行中；原文日期：2026-12-29。

来源：[Google 安全公告](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)

### 2. Capstone 推出 Tephra AI，首位客户已安装定价工具

![已使用与计划中的模块。客户安装：定价工具，Valley Mason Supply 已安装，效果来自客户自述；公司使用：Tephra Core，Capstone 称已用于自身日常业务；后续计划：采购等模块，发票匹配、配送与会计仍在计划中](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/capstone-tephra-first-customer-20261229.svg)

使用情况来自 Capstone 新闻稿；后续模块仍为计划。

Capstone 宣布推出面向建材业务的软件子公司 Tephra AI，并称 Valley Mason Supply 已安装其工具。更广的业务模块仍在计划中。

建材企业 Capstone 12 月 29 日宣布推出软件子公司 Tephra AI。公司称，原有客户 Valley Mason Supply 已于当月签约并安装工具，其中包括定价功能。客户在新闻稿中表示，使用软件的第一天完成了一次定价更新，用了数小时；此前同类工作需要数天或数周。

Capstone 称，其自身日常业务已使用 Tephra Core；Tephra Vision 则面向石材住宅效果预览和报价。采购、发票匹配、配送及会计模块和 2027 年更广部署仍属计划。新闻稿没有提供独立效果评估。

分类：产业；状态：首位客户已安装，后续模块为计划；原文日期：2026-12-29。

来源：[Capstone 公司公告](https://capstoneholdingcorp.com/capstone-nasdaq-caps-launches-tephra-ai-software-subsidiary-signs-first-customer-and-targets-20-of-run-rate-ebitda-by-year-end-2027/)
来源：[Business Wire 新闻稿分发](https://investor.wedbush.com/wedbush/article/bizwire-2026-12-29-capstone-nasdaq-caps-launches-tephra-ai-software-subsidiary-signs-first-customer-and-targets-20-of-run-rate-ebitda-by-year-end-2027)

### 3. vLLM-Omni 与 SGLang 接入 MAGI-2 音视频生成

![模型规模与使用边界。模型主干：482.26B，vLLM 团队列出的扩散主干参数量；视频路径：26.72B，每次前向的视频 token 路径参数量；商用许可：须书面授权，权重社区许可对商业用途有额外限制](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/magi2-serving-support-20261229.svg)

参数来自 vLLM 技术说明；许可条件以模型权重许可为准。

两个推理框架合并 MAGI-2 支持，提供文本及参考媒体生成音视频的接入路径。模型权重的商业使用受单独许可约束。

vLLM-Omni 和 SGLang 的维护者在 12 月 29 日分别合并 MAGI-2 支持。Sand.ai 此前已公开模型权重；新接入让框架用户可以从文本或参考图像、视频和音频生成带声视频。

vLLM 团队列出的扩散主干约有 4820 亿参数，视频 token 路径每次前向约涉及 267 亿参数。SGLang 维护者报告了多卡和分层卸载支持，并在自己的硬件环境中测试。权重采用 MAGI Model Community License，商业用途需要事先取得书面授权。

分类：开源；状态：框架支持已合并，权重许可有限制；原文日期：2026-12-29。

来源：[vLLM-Omni 合并记录](https://github.com/vllm-project/vllm-omni/pull/13235)
来源：[SGLang 合并记录](https://github.com/sgl-project/sglang/pull/62561)
来源：[vLLM 技术说明](https://vllm.ai/blog/2026-12-29-magi2-day0)
来源：[MAGI-2 权重许可](https://huggingface.co/sand-ai/MAGI-2/blob/43a3c128df8df62625dde2742306ce401c3cef34/LICENSE)

### 4. LangChain core 1.9.8 修复消息字典转换时的字段归属

![消息字段如何转换。输入：消息字典，convert_to_messages 解析顶层字段；已声明：消息构造器，例如 usage_metadata 交给目标消息类；其他字段：additional_kwargs，未知字段合并；已有嵌套字段不提升](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/langchain-core-198-20261229.svg)

顶层字段按目标消息类处理；嵌套的旧字段不会自动提升。

LangChain core 1.9.8 修复 convert_to_messages 对已声明字段的处理，避免把用量等字段误放入 additional_kwargs。

LangChain 12 月 29 日发布 core 1.9.8。版本修复了 convert_to_messages 转换消息字典时的字段归属：消息类声明的顶层字段现在会传给构造器，其他字段仍合并到 additional_kwargs。

维护者举例说，先前 AIMessage 序列化后再转换，usage_metadata 可能留在 additional_kwargs 中，消息对象上的用量字段反而为空。现在无效字段值会触发 ValidationError；已嵌套在 additional_kwargs 中的旧字段不会自动提升到顶层。

分类：开源；状态：版本已发布；原文日期：2026-12-29。

来源：[LangChain core 发布记录](https://github.com/langchain-ai/langchain/releases/tag/langchain-core%3D%3D1.9.8)
来源：[LangChain 修复记录](https://github.com/langchain-ai/langchain/pull/42696)

### 5. RTS-Bench 比较模型保存笔记后的复测与迁移

![首次成功后的对照。起点：首次成功，在相同已解题状态比较笔记条件；对照：对应或乱序笔记，两类笔记长度匹配，每次清空历史；观察：五次复测，两款 Qwen 有收益，Phi 合并结果不确定](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/rts-bench-memory-repeatability-20261229.svg)

实验设计来自论文；复测与变体迁移分别评估。

研究者用 RTS-Bench 区分任务首次成功后的重复作答和变体迁移；两款 Qwen 模型在特定笔记对照中出现复测收益。

RTS-Bench 论文列入 arXiv 12 月 29 日的新论文列表。研究者在模型首次解题成功后保存状态，每次清空历史，再随机比较保留任务笔记、使用等长乱序笔记等条件。论文于 12 月 28 日提交。

作者报告，在五次复测中，两款 Qwen 模型使用对应任务笔记时比使用等长乱序笔记更容易重复成功；Phi-4-mini 的合并结果尚不确定。对其他记忆策略和变体的比较没有给出同样稳定的优势，结果限于论文测试的模型与任务。

分类：研究；状态：论文已公开，结果为作者实验；原文日期：2026-12-29。

来源：[RTS-Bench 论文](https://arxiv.org/abs/2612.45009v1)
来源：[arXiv 新论文列表](https://arxiv.org/list/cs.AI/new)
来源：[arXiv 公告时间规则](https://info.arxiv.org/help/availability.html)

### 6. Wolters Kluwer 完成收购临床决策支持公司 AgileMD

![签约与交割。11 月 13 日：宣布签约，AgileMD 公布收购协议；12 月 29 日：完成交割，Wolters Kluwer Health 确认收购完成](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/wolters-kluwer-agilemd-close-20261229.svg)

时间来自双方公告；产品整合进度未披露。

Wolters Kluwer Health 宣布完成对 AgileMD 的收购。双方在 11 月公布签约，AgileMD 的产品面向临床流程和住院风险监测。

Wolters Kluwer Health 12 月 29 日宣布完成收购 AgileMD。双方此前于 11 月 13 日公布签约；这次公告确认交易已交割。

AgileMD 在签约公告中介绍，Clinical Pathways 可把本地临床指南嵌入电子健康记录，eCART 用于持续评估住院患者的恶化风险。双方此前提出将这些能力与 UpToDate 结合；完成交割的公告没有说明整合产品已经上线。

分类：产业；状态：交易已完成，整合效果未披露；原文日期：2026-12-29。

来源：[Wolters Kluwer 新闻稿](https://www.globenewswire.com/news-release/2026/12/29/3428170/0/en/wolters-kluwer-completes-acquisition-of-clinical-decision-support-platform-agilemd.html)
来源：[AgileMD 签约公告](https://www.agilemd.com/post/agilemd-joins-wolters-kluwer)

## GitHub 今日关注

采集时间：2026-12-30 08:00 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 2,086 stars today · 12,964 total Stars · 1,070 forks
2. [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) · 2,508 stars today · 30,350 total Stars · 5,339 forks
3. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 1,197 stars today · 23,744 total Stars · 3,069 forks
4. [thisnick/agent-wechat](https://github.com/thisnick/agent-wechat) · 1,877 stars today · 5,106 total Stars · 2,115 forks
5. [shinyobjectz/raea](https://github.com/shinyobjectz/raea) · 295 stars today · 7,747 total Stars · 593 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**0x0funky/agent-sprite-forge**：为编码智能体提供生成二维角色、动作和地图的技能。 适合：适合用智能体快速制作二维游戏素材原型。 项目原始资料：[项目文档](https://github.com/0x0funky/agent-sprite-forge/blob/main/README.md)。

**Thysrael/Horizon**：从多源收集资讯并用模型筛选、去重和生成中英日报。 适合：适合搭建个人技术资讯雷达。 项目原始资料：[项目文档](https://github.com/Thysrael/Horizon/blob/main/README.md)。

**历史归档**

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
