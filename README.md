# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-29。共 46 期、339 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-29 08:00 UTC+8；OpenRouter 页面标注 Usage data through 2026-12-28，最近 24 个完整小时为 2026-12-28 00:00 至 2026-12-29 00:00 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.001 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 19.4T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 日榜，页面标注 2026-12-28，窗口见上 |
| 开源关注 | 191,752 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 25,868,547 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-29

**WEX 公开智能体网关实践，AI 法草案进入初审**

WEX 披露共享 MCP 网关的生产数据与权限设计。中国 AI 法草案进入初审，Codex Cloud、文档识别模型与开源工具更新。

每日精选，第 046 期。收录范围：2026-12-28 08:00 之后至 2026-12-29 08:00（Asia/Singapore）。
实际首次整理：2026-12-29 08:52 UTC+8。

## 本期讲透

### WEX 公开 AgentCore 网关案例，90 天处理约 1420 万次 MCP 请求

![共享网关的运行规模。MCP 请求：约 1420 万次，90 天生产网关请求；工具调用：约 99.4 万次，包含在 MCP 请求中；生产网关：超过 20 个，覆盖多个企业系统](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/wex-agentcore-mcp-gateway-case-20261228.svg)

WEX 与 AWS 自报。请求及工具调用统计截至 12 月 1 日的 90 天，网关数为案例披露的规模。

WEX 与 AWS 公开共享 MCP 网关的生产数据和身份设计。案例称网关已运行数月，Cedar 策略仍在分域启用强制执行。

WEX 与 AWS 在美国太平洋时间 12 月 28 日发表案例，介绍公司如何用 Amazon Bedrock AgentCore 搭建共享 MCP 网关。此前各团队分别连接 Jira、GitHub 等系统，认证方式不一。案例称生产网关自 2026 年 5 月运行，这次公开了架构和使用数据。

按双方披露，截至 12 月 1 日的 90 天里，生产网关处理约 1420 万次 MCP 请求，其中约 99.4 万次是工具调用。超过 20 个生产网关覆盖多个系统，接入者包括近 6500 名员工和团队构建的智能体。请求数和工具调用数是不同口径。

案例称，网关先验证 Okta 身份，再为下游系统获取相应凭证。WEX 当时仍以仅记录模式运行 Cedar 策略，并逐个服务域启用强制执行。上述运行数字来自参与方，案例未提供独立审计结果。

**相较之前，变化在哪里？** WEX 和 AWS 公开了此前分散集成转向共享 MCP 网关的设计，以及已运行数月的生产使用数据。

**现在谁能用？** 需要为员工和智能体统一接入企业工具的团队，可以参考案例中的身份、下游凭证和分域网关设计。

**还有什么没验证？** 数字来自 WEX 与 AWS，该案例未提供独立审计结果。Cedar 策略当时以仅记录模式运行，强制执行仍在分域推进。

分类：产业；状态：案例已公开，运行数据由参与方披露；原文日期：2026-12-28。

来源：[AWS 与 WEX 案例](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/)

## 精选快讯

### 1. 中国人工智能法草案提请初次审议，共六章 81 条

![初次审议的草案范围。草案规模：六章 81 条，涉及发展、治理与国际合作；治理安排：分级分类，提出全生命周期安全风险防治；立法进度：初次审议，12 月 28 日提请常委会会议](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/china-ai-law-first-reading-20261228.svg)

来源为新华社对草案的介绍。初次审议不代表已经通过或生效。

新华社报道，人工智能法草案于 12 月 28 日提请全国人大常委会会议初次审议，涉及发展、治理和国际合作。

《中华人民共和国人工智能法（草案）》于 12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议。新华社报道称，草案共六章 81 条，涉及人工智能发展、治理和国际合作。

草案提出建立国家层面的协调机制、覆盖全生命周期的安全风险防治体系，并设置分级分类治理安排。报道还提到关键人工智能的治理和相关法律责任。本次处于初次审议阶段，报道没有宣布草案通过或给出生效日期。

分类：治理；状态：草案已提请初次审议；原文日期：2026-12-28。

来源：[新华社](https://www.news.cn/20261228/f895464153e04f6c82c9b9446caace8a/c.html)

### 2. Codex Cloud 支持在浏览器预览 iPhone 和 iPad 应用

![从云端任务到应用预览。选择环境：Codex Cloud，使用有访问权限的云环境；提出请求：展示应用预览，在聊天旁试用支持的控件；继续修改：反馈给 Codex，手机用环境拥有者账号打开链接](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/codex-cloud-ios-preview-20261228.svg)

来源为 OpenAI 社区与帮助文档。预览在浏览器打开，原生安装仍需 Xcode。

OpenAI 介绍 Codex Cloud 的 iOS 应用预览。拥有相应云端访问权限的 Plus、Pro 和 Business 用户可在浏览器中试用。

OpenAI 在 12 月 28 日 20:16 UTC（新加坡时间 29 日 04:16）的开发者社区帖子中介绍了 Codex Cloud 的 iPhone 和 iPad 应用预览。用户在云端任务中描述应用并要求展示预览，就能在聊天旁试用控件，再让 Codex 继续修改。

OpenAI 的帮助文档称，手机可用拥有该云环境的账号打开聊天中的私密链接。预览不会安装原生应用，构建、签名和安装仍需要配有 Xcode 的 Mac。

分类：产品；状态：浏览器预览已介绍；原文日期：2026-12-28。

来源：[OpenAI 开发者社区](https://community.openai.com/t/build-and-preview-iphone-apps-from-your-iphone/1450446)
来源：[OpenAI 帮助文档](https://help.openai.com/en/articles/20001545-using-codex-cloud)

### 3. AutoGPT 平台 0.12.27加入团队专家的定时研究流程

![团队定时任务的范围。任务设置：选择团队连接，团队专家管理者选择可用连接；执行范围：读取与研究，可写任务结果，不发送或修改外部内容；结果访问：通过 API，项目称独立页面尚未推出](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/autogpt-platform-01227-20261228.svg)

来源为项目发布说明。相关功能要求启用组织。

AutoGPT 发布 Platform v0.12.27，介绍组织内专家的定时流程、连接权限与额度控制。

AutoGPT 在 12 月 28 日发布 Platform v0.12.27。对启用组织功能的账户，负责管理团队专家的人可为其设置定时任务，并选择任务能使用的团队连接。

发布说明称，定时任务可以读取资料、研究并写下结果，不能发送、发布或修改外部内容。任务读取团队账户后会关闭网页访问。团队成员目前可通过 API 查看例行任务结果，独立页面尚未推出。发布说明还称，团队专家的额度限制也会限制其付费工具。

分类：开源；状态：版本已发布；原文日期：2026-12-28。

来源：[AutoGPT 发布说明](https://github.com/Significant-Gravitas/AutoGPT/releases/tag/autogpt-platform-beta-v0.12.27)

### 4. 阿里 Open Code Review 1.15.4 调整代码评审分组

![评审分组如何确定。模型建议：允许集合重叠，模型提出可能相关的文件；本地规划：结合文件关系，优先考虑源码与测试等关联；分组归属：每个目标一组，没有模型建议时规划器也可运行](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/alibaba-open-code-review-1154-20261228.svg)

来源为发布说明与合并请求。文件关联使用词法线索，可能受模型建议影响。

Open Code Review 1.15.4 将评审分组交给本地规划器结合文件关系处理，并修复部分评论提交问题。

阿里开源的 Open Code Review 在 12 月 28 日发布 v1.15.4。新版本允许模型提出可能重叠的分组，再由本地规划器结合源码与测试、声明与调用等关系，为每个目标文件确定归属。

对应合并请求称，规划器也能在没有模型建议时工作，并可为评审提示加入有限的相关文件只读内容。发布说明还列出对未包装代码评论提交的修复。声明与调用关系使用词法线索，无法代替完整的符号解析。

分类：开源；状态：版本已发布；原文日期：2026-12-28。

来源：[Open Code Review 发布说明](https://github.com/alibaba/open-code-review/releases/tag/v1.15.4)
来源：[分组合并请求](https://github.com/alibaba/open-code-review/pull/2468)

### 5. Ultralytics 8.4.265 修复 NumPy 2.6 下的 TensorFlow 导出

![TensorFlow 导出兼容修复。触发条件：NumPy 2.6，内置 issubdtype 无法附加属性；兼容处理：Python 包装，需要时包装调用以便 TensorFlow 导入；项目测试：两种导出格式，SavedModel 与 GraphDef 对照 PyTorch](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/ultralytics-84265-20261228.svg)

来源为项目发布说明与修复请求。检测对照使用 YOLO26n 和 bus.jpg。

Ultralytics 8.4.265 针对 NumPy 2.6 与 TensorFlow 2.22.1 的导入兼容问题提供包装处理。

Ultralytics 在 12 月 28 日 19:50 UTC（新加坡时间 29 日 03:50）发布 8.4.265，修复 NumPy 2.6 与 TensorFlow 2.22.1 搭配时的导入问题。项目称，NumPy 将 issubdtype 变为内置函数后，TensorFlow 导入时无法为它设置属性，影响 SavedModel 和 GraphDef 导出与推理。

新版在需要时用 Python 函数包装该调用，旧版 NumPy 不受这一改动影响。项目在 YOLO26n 和 bus.jpg 的测试中报告，两种导出格式与 PyTorch 得到相同检测结果。其他模型和环境仍需分别验证。

分类：开源；状态：版本已发布，测试由项目报告；原文日期：2026-12-28。

来源：[Ultralytics 发布说明](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.265)
来源：[Ultralytics 修复请求](https://github.com/ultralytics/ultralytics/pull/28065)

### 6. Ant Digital 开放 DT-OCR-1.0 权重与文档解析代码

![从页面区域到文档内容。页面布局：PP-DocLayoutV4，定位区域并确定阅读顺序；内容识别：DT-OCR 0.8B，读取文本、表格与公式；文档输出：Markdown / JSON，表格用 HTML，公式用 LaTeX](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/ant-dt-ocr-10-weights-20261228.svg)

来源为模型卡与代码仓库。整页解析使用布局模型和识别模型两个环节。

DT-OCR-1.0 的 0.8B 识别模型权重与配套代码公开，可识别文本、表格和公式，整页解析还需布局模型。

Ant Digital Technologies 在 12 月 28 日上传 DT-OCR-1.0 权重，并公开配套代码。模型卡称，这个 0.8B 识别模型在 Qwen3.5 基础上微调，用于读取印刷文本、表格和数学公式。

处理整页 PDF 或图片时，项目先用 PP-DocLayoutV4 定位并排列区域，再由 DT-OCR 识别内容，输出 Markdown 或结构化 JSON。模型卡标注 Apache 2.0 许可证；项目报告的评测成绩仍需结合具体文档和部署环境验证。

分类：模型；状态：权重与代码已公开；原文日期：2026-12-28。

来源：[Hugging Face 权重提交](https://huggingface.co/inclusionAI/DT-OCR-1.0/commit/cee6d9c16fba1ee81d8701832f0c7605fcf469ef)
来源：[DT-OCR 初始代码提交](https://github.com/ant-research/DT-OCR/commit/5db57dcbd0fc528e10313095201b1d38239555b6)
来源：[DT-OCR 模型卡](https://huggingface.co/inclusionAI/DT-OCR-1.0/blob/ce2355bc1e68d85fe3af6368055f263f4b7ba647/README.md)

## GitHub 今日关注

采集时间：2026-12-29 08:01 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 1,492 stars today · 10,688 total Stars · 922 forks
2. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 1,853 stars today · 22,625 total Stars · 2,960 forks
3. [thisnick/agent-wechat](https://github.com/thisnick/agent-wechat) · 841 stars today · 3,477 total Stars · 1,569 forks
4. [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) · 1,546 stars today · 28,185 total Stars · 4,951 forks
5. [NVIDIA/warp](https://github.com/NVIDIA/warp) · 680 stars today · 8,674 total Stars · 866 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**0x0funky/agent-sprite-forge**：项目提供面向编码智能体的技能，用于生成二维游戏角色、动作和地图。 适合：适合需要快速制作并在浏览器中试玩二维游戏素材的原型工作。 项目原始资料：[项目文档](https://github.com/0x0funky/agent-sprite-forge/blob/main/README.md)。

**NVIDIA/warp**：Warp 将 Python 函数即时编译为可在 CPU 或 GPU 运行的内核，用于仿真和机器学习。 适合：适合希望在 Python 工作流中编写可微分物理仿真内核的开发者。 项目原始资料：[项目文档](https://github.com/NVIDIA/warp/blob/main/README.md)。

**历史归档**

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
