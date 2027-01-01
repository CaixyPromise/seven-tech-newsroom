# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2027-01-01。共 49 期、357 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2027-01-01 08:01 UTC+8。OpenRouter 页面标记截至 2026-12-31，用量窗口为 2026-12-31 00:00 至 2027-01-01 00:00 UTC，共 24 个完整小时。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.001 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 17.7T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 页面标记 2026-12-31，最近 24 个完整小时 |
| 开源关注 | 192,063 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 24,506,005 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings?view=day)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2027-01-01

**千问更新语音服务，开源推理工具扩展多模态支持**

千问发布 Audio 4；llama.cpp 与 vLLM-Omni 更新推理支持。Hermes Agent 发布 Canary，Grok 5 测试范围由马斯克公布。

每日精选，第 049 期。收录范围：2026-12-31 08:00 之后至 2027-01-01 08:00（Asia/Singapore）。
实际首次整理：2027-01-01 08:32 UTC+8。

## 本期讲透

### 千问发布 Audio 4，实时语音可边对话边委派任务

![三类语音服务的分工。实时对话：Live，双向语音，支持任务委派；语音识别：ASR · 153 种，流式说话人区分需获邀；语音合成：TTS · 138 种，音色与表达风格分别控制](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/qwen-audio-4-launch-20261231.svg)

功能与语言覆盖来自千问；数字为厂商公布的覆盖数量。

千问发布 Live、ASR 和 TTS 三类语音模型。Live 支持双向语音交互，并可把任务交给应用或后台模型处理。

千问团队 12 月 31 日发布 Qwen-Audio-4 系列，分别面向实时对话、语音识别和语音合成。Live 可以同时听和说，团队表示用户能在对话期间补充指令或调整任务。ASR 用于转写，流式说话人区分功能需获邀使用。TTS 则把音色和表达风格分开控制。

上一代 Qwen-Audio-3.1-Live 已支持双向对话。新版文档把任务处理分为由应用执行和由云端调用后台模型两种方式，并提供待机与恢复设置。开发者接入 4 代时要使用新的 Live 接口路径，按文档配置任务委派方式；旧版 realtime 路径仍可用，但文档称其不再维护。

千问称 ASR 覆盖 153 种语言，TTS 覆盖 138 种。QwenCloud 将 Live 列为新加坡和北京可接入的服务，实际调用需要对应地域的密钥。语言覆盖和实时效果仍需用目标口音、重叠发言与工具调用场景实测，发布声明没有给出逐语言的独立测试结果。

**相较之前，变化在哪里？** 3.1 Live 已支持双向对话。4 代文档列出应用与后台模型两种任务处理方式，提供新的 Live 接口及待机恢复设置。

**现在谁能用？** QwenCloud 列出新加坡和北京服务，开发者需使用对应地域密钥，并配置任务委派方式。

**还有什么没验证？** 语言数量来自千问，尚缺逐语言及真实多人交谈的独立验证；业务工具调用和中断恢复也需在目标场景测试。

分类：模型；状态：服务已列出，覆盖数字为厂商说明；原文日期：2026-12-31。

来源：[千问官方公告](https://x.com/Alibaba_Qwen/status/2138470285439598687)
来源：[QwenCloud Live 文档](https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live)
来源：[QwenCloud ASR 文档](https://docs.qwencloud.com/models/qwen-audio-4-asr-streaming)
来源：[QwenCloud TTS 文档](https://docs.qwencloud.com/models/qwen-audio-4-tts)
来源：[QwenCloud Live 接口概览](https://docs.qwencloud.com/api-reference/qwen-audio-live/overview)

## 精选快讯

### 1. llama.cpp 1.3.0 增加模型支持与磁盘层专家缓存

![本地推理的三处更新。模型支持：GLM-5.4 等，新增多个架构的支持；专家缓存：磁盘主机层，可预热并自动适配；服务端：持久提示缓存，新增可选缓存方式](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/llama-cpp-130-20261231.svg)

功能依据维护者发布说明，硬件效果需要分别测量。

llama.cpp 发布 1.3.0，加入多种模型支持，并扩展混合专家模型缓存、服务端提示缓存和预分词实现。

llama.cpp 12 月 31 日发布 1.3.0，列出 GLM-5.4、Mistral NemoChonk Nano/Flash 和 Microsoft Aion Instruct 等模型的支持。版本也更新了 ggml，调整了本地推理和服务端接口。

面向混合专家模型，维护者加入可由磁盘支撑的主机缓存、预热和自动适配选项，并提供按需启用的 BF16 激活及稀疏 KV 卸载。服务端新增持久提示缓存选项，预分词改用专用引擎。实际收益取决于模型、硬件与存储配置，发布说明没有给出统一的加速比例。

分类：开源；状态：正式版本已发布；原文日期：2026-12-31。

来源：[llama.cpp 1.3.0 发布说明](https://github.com/ggml-org/llama.cpp/releases/tag/v1.3.0)

### 2. vLLM-Omni 0.36 增加实验性全双工服务

![双工配置与实时接口。默认双工：16 个会话，上下文 32,768 token；H200 配置：32 个会话，H200 配置上限，需实测；实时接口：转写与翻译，MiniCPM-o 5.5 支持仍属实验性](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/vllm-omni-0360-20261231.svg)

会话数来自项目的 MiniCPM-o 5.5 配置，不是吞吐测试。

vLLM-Omni 0.36.0 支持 MiniCPM-o 5.5 的轮流与全双工服务，并扩展实时转写、翻译和视频接口。

vLLM-Omni 12 月 31 日发布 0.36.0。项目将 MiniCPM-o 5.5 的轮流对话和全双工服务列为实验性支持，同时将自回归和生成阶段的异步调度统一到 Model Runner V2，扩散阶段仍用专用运行器。发布说明称，本版合并 1,055 项变更，来自 269 位贡献者。

部分模型的实时接口增加转写和中英同时翻译，Vidu S3 Mini、Pro 的视频流水线也可通过实时视频端点流式输出。项目给出的 MiniCPM-o 5.5 默认双工配置允许 16 个会话、上下文为 32,768 token；单独的 H200 配置将上限提高到 32 个。H200 的 32 会话为配置上限，实际容量仍需在该硬件上验证。

分类：开源；状态：正式版本已发布，双工支持为实验性；原文日期：2026-12-31。

来源：[vLLM-Omni 0.36.0 发布说明](https://github.com/vllm-project/vllm-omni/releases/tag/v0.36.0)
来源：[vLLM-Omni 双工支持合并请求](https://github.com/vllm-project/vllm-omni/pull/13432)

### 3. Hermes Agent 发布桌面端 Canary，加入库内文本搜索

![桌面端搜索与安装检查。库文件：按需搜索，限已索引的合格文本文件；应用内浏览器：登录弹窗，支持新标签处理；安装检查：Passed，发布页列出原生安装与聊天检查](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/hermes-agent-canary-20261231.svg)

功能和冒烟状态来自维护者的 Canary 发布说明。

Hermes Agent 发布 1.1.2 的 Canary 构建，桌面端可按需搜索库内符合条件的文本文件。

Nous Research 12 月 31 日发布 Hermes Agent 1.1.2 的 Canary 构建。更新说明列出桌面端按需搜索库内符合条件的文本文件、在应用内浏览器处理登录弹窗和新标签，以及保存文件后保留编辑器等改动。

发布页提供 Apple Silicon macOS 的 DMG，以及 Windows ARM64、x64 的 MSIX。原生冒烟表将 macOS 的 DMG 和 ZIP、两种 Windows MSIX 的安装与聊天检查标为通过。此次为 Canary 预览构建，检查结果来自维护者；文本搜索只覆盖已索引的文本文件，仍需在目标环境中验证。

分类：开源；状态：Canary 预览已发布；原文日期：2026-12-31。

来源：[Hermes Agent Canary 发布说明](https://github.com/NousResearch/hermes-agent/releases/tag/canary.20261231T064742Z-v1.1.2)
来源：[Hermes Agent 文本搜索合并请求](https://github.com/NousResearch/hermes-agent/pull/179953)

### 4. 马斯克称 Grok 5 测试版向少量用户开放

![开放范围与待核实项目。测试范围：少量用户，马斯克称用于收集反馈；工程基准：未公布分数，未列任务与对照模型；公开接入：时间未公布，帖文未给出申请入口或价格](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/grok-5-select-beta-20261231.svg)

开放范围来自马斯克帖文；未公布可复核的工程测试数据。

马斯克称 Grok 5 beta 已向少量用户开放以收集反馈，尚未公开工程测试的具体分数或普遍接入方式。

马斯克在 12 月 31 日的 X 帖文中称，新模型可以叫作 Grok 5，测试版已向少量用户开放，目的是收集仍需改进之处的反馈。他同时称，模型在部分 Tesla 和 SpaceX 的真实工程基准上超过已公开的前沿模型。

帖文没有列出任务、对照模型、分数或测试方法，也没有公布公开申请入口、API 价格和全面开放日期。现阶段只能确认这是马斯克对有限测试的表述，无法据此判断模型在其他任务上的表现。

分类：模型；状态：有限测试由马斯克宣布；原文日期：2026-12-31。

来源：[马斯克在 X 的公告](https://x.com/elonmusk/status/2138440381725319215)
来源：[BSCN 报道](https://bsc.news/news/musk-grok-5-beta-select-users)

## GitHub 今日关注

采集时间：2027-01-01 08:02 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 1,260 stars today · 15,922 total Stars · 1,288 forks
2. [mattpocock/skills](https://github.com/mattpocock/skills) · 1,489 stars today · 363,584 total Stars · 30,739 forks
3. [KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon) · 207 stars today · 55,990 total Stars · 6,609 forks
4. [opendatalab/MinerU](https://github.com/opendatalab/MinerU) · 968 stars today · 90,562 total Stars · 7,270 forks
5. [soxoj/maigret](https://github.com/soxoj/maigret) · 152 stars today · 42,921 total Stars · 3,573 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**0x0funky/agent-sprite-forge**：项目提供给编码智能体使用的技能，用文字需求制作二维游戏角色、动作和地图。 适合：适合制作二维游戏素材和可在浏览器试玩的原型。 项目原始资料：[项目文档](https://github.com/0x0funky/agent-sprite-forge/blob/main/README.md)。

**opendatalab/MinerU**：MinerU 可解析 PDF 和办公文档，提取文字、表格、公式与图像并输出 Markdown 或结构化 JSON。 适合：适合把扫描文档和复杂版式整理成检索或模型输入。 项目原始资料：[项目文档](https://github.com/opendatalab/MinerU/blob/master/README.md)。

**历史归档**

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
