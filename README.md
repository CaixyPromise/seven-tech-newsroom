# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-26。共 43 期、321 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-26 09:05 UTC+8；OpenRouter 页面标记 Usage data through 2026-12-25，最近 24 个完整小时为 2026-12-25 01:00 至 2026-12-26 01:00 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.00095 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 18T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 公开日榜，页面标记 2026-12-25 |
| 开源关注 | 191,405 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 26,812,058 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-26

**Dify 测试智能体接入工作流草稿**

Dify 1.21.1 更新工作流接入与升级说明，NII 公布 8B 模型，推理和代码评审工具同步更新。

每日精选，第 043 期。收录范围：2026-12-25 09:00 至 2026-12-26 09:00（Asia/Singapore）。
实际首次整理：2026-12-26 09:32 UTC+8。

## 本期讲透

### Dify 1.21.1 测试让编程智能体操作工作流草稿

![工作流接入与升级边界。接入：插件 + difyctl，浏览器登录自托管工作区；授权：MCP OAuth，按客户端限定读写与工作区；升级：v4 检查点，优先升级恢复任务的工作进程](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/dify-1211-agent-plugin-20261225.svg)

来源为 Dify 1.21.1 发布说明，插件为测试版。

Dify 1.21.1 增加测试版插件和命令行工具，允许本地编程智能体连接自托管工作区，并提示暂停任务的升级顺序。

Dify 12 月 25 日发布 1.21.1，提供测试版 Dify 插件和配套的 difyctl 命令行工具。本地 Claude Code、Codex 等编程智能体可以通过浏览器登录自托管工作区，描述、审查、测试并批准 Workflow 或 Chatflow 草稿。发布说明将这一接入方式标为测试版。

这次更新也扩展了 MCP 的 OAuth 权限设置。用户可以按客户端选择只读或读写，并限定到当前工作区或已授权工作区，实际操作仍受用户权限约束。画布的 Point and Talk 功能支持语音输入，使用时需要配置语音转文字服务。

自托管团队升级时还需留意暂停任务的恢复路径。Graphon 0.10 会写入 v4 检查点，1.21.0 的工作进程无法读取。维护者建议先升级负责恢复任务的工作进程，回滚时最后处理它们，并先排空旧消费者。插件在实际项目中的测试覆盖率、延迟和既有自定义工作流兼容性仍需团队自行验证。

**相较之前，变化在哪里？** 1.21.1 提供测试版插件和 difyctl，让本地编程智能体连接自托管工作区处理工作流草稿，并更新 MCP 授权方式。

**现在谁能用？** 已部署 Dify 的团队可以按权限试用插件；升级维护者需按发布说明处理暂停任务的恢复进程。

**还有什么没验证？** 插件仍处于测试阶段，真实项目的兼容性、延迟与测试覆盖率尚需在具体环境验证。

分类：开源；状态：版本已发布，智能体插件为测试版；原文日期：2026-12-25。

来源：[Dify](https://github.com/langgenius/dify/releases/tag/1.21.1)

## 精选快讯

### 1. Ling-3.3-flash 模型卡披露百万上下文与多模态输入

![模型卡列出的规模。总参数：约 560B，混合专家架构；激活参数：约 25B，每个 token 激活；上下文：1M token，文本、图像和视频输入](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/inclusionai-ling33-flash-card-20261225.svg)

参数为模型卡的近似值，实际部署资源需单独测量。

12 月 25 日更新的模型卡介绍 Ling-3.3-flash 的稀疏参数和输入范围，独立评测提供了另一组测量结果。

inclusionAI 12 月 25 日更新的 Ling-3.3-flash 模型卡称，模型采用混合专家架构，总参数约 5,600 亿，每个 token 激活约 250 亿。卡片标注 100 万 token 上下文，支持文本、图像和视频输入，输出为文本，模型以 MIT 许可证提供。

模型卡给出了使用 SGLang 和 vLLM 运行的示例。Artificial Analysis 的公开页面将该模型的智能指数列为 41，并记录 AA-Omniscience 准确率约 34%。这些数值来自该机构的评测设置，不能直接代表具体业务数据上的表现。部署前仍需按硬件、输入长度和并发量测量资源需求。

分类：模型；状态：模型卡已更新；原文日期：2026-12-25。

来源：[inclusionAI](https://huggingface.co/inclusionAI/Ling-3.3-flash)
来源：[Artificial Analysis](https://artificialanalysis.ai/models/ling-3-3-flash)

### 2. 日本 NII 发布 LLM-jp-4.2 8B 思考模型

![NII 公布的五领域平均分。4.1 8B：55.45，原有 8B 模型；4.1 33B：65.16，原有 33B 模型；4.2 8B：67.14，加入强化学习](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/nii-llm-jp-42-8b-20261225.svg)

同一公告中的机构自测平均分，横轴从零开始。

日本国立情报学研究所公布 LLM-jp-4.2 8B，在延续基础模型的同时加入强化学习。

日本国立情报学研究所 12 月 25 日公布 LLM-jp-4.2 8B thinking。公告称，模型沿用 4.1 的预训练基础，扩充训练数据并加入强化学习，规模约 86 亿参数。研究所提供模型权重和运行说明，便于开发者在自己的环境中测试。

按研究所公布的五个领域平均成绩，4.1 8B 为 55.45，4.2 8B 为 67.14，4.1 33B 为 65.16。研究所还提到后续计划中的 32B-A3B 和 33B 版本，这些版本此次尚未发布。现有分数来自研究所的测试，跨机构复现和实际业务效果仍待验证。

分类：研究；状态：权重已公开；原文日期：2026-12-25。

来源：[NII](https://llmc.nii.ac.jp/topics/llm-jp-4-2-8b/)
来源：[LLM-jp](https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking)

### 3. vLLM 0.36.0 更新 Qwen4 MoE 和多种硬件支持

![Qwen4 MoE 的后端范围。NVIDIA：CUDA，默认安装渠道为 CUDA 13.2；AMD：ROCm，ROCm 10.1 使用独立索引；Intel：XPU，使用独立 wheel 索引](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/vllm-0360-release-20261225.svg)

发布说明列出的后端，具体量化组合需核对。

vLLM 0.36.0 更新模型和推理后端支持，并说明不同硬件的安装渠道。

vLLM 12 月 25 日发布 0.36.0。维护者称，Qwen4 MoE 的支持覆盖 NVIDIA CUDA、AMD ROCm 和 Intel XPU，版本也增加了 Molmo3、Cohere Transcribe 2.0 和 Sirocco-ASR-v1 等模型支持。不同硬件和量化组合的可用功能以发布说明为准。

该版本还列出 Hopper SM90 上通过 FlashAttention 4 使用 FP8 KV 注意力的改动。安装时默认 CUDA 渠道为 13.2，ROCm 10.1 和 XPU 使用各自的 wheel 索引。发布说明没有给出所有硬件组合的统一性能结论，部署者仍需结合现有驱动和模型测试。

分类：基础设施；状态：版本已发布；原文日期：2026-12-25。

来源：[vLLM](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)

### 4. LiteLLM 1.115.1 修复工具调用签名与管理页面

![修复与部署检查。工具调用：签名修复，部分请求此前返回 400；管理页面：修复 404，适用于 pip 安装场景；数据库：检查密码，内置 PgBouncer 拒绝空密码](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/litellm-1151-release-20261225.svg)

按 LiteLLM 发布说明整理，数据库提醒仅涉及相关配置。

LiteLLM 1.115.1 修复部分 Claude 工具调用的签名错误，并提醒使用内置 PgBouncer 的部署检查数据库密码。

LiteLLM 12 月 25 日发布 1.115.1。维护者修复了 Claude 在输出文本后再次思考并调用工具时，部分请求返回 400 和无效签名的问题。发布说明列出 AWS Bedrock Converse 和 /v1/responses 等受影响路径。

版本也修复了通过 pip 安装后 Admin UI 返回 404 的问题。内置 PgBouncer 更新到 1.26.2 后会拒绝空密码，使用相关 spend-log collector 与内置 PgBouncer 的部署需要检查 DATABASE_URL 是否包含密码。维护者称未启用该功能的默认部署不受这一项影响。

分类：开源；状态：版本已发布；原文日期：2026-12-25。

来源：[LiteLLM](https://github.com/BerriAI/litellm/releases/tag/v1.115.1)

### 5. Open Code Review 1.15.2 修复评审任务取消与预算检查

![评审任务的三项变化。PR 状态：取消待处理任务，关闭或合并后取消检查与评审；预算：等待后复查，重新检查 token 预算；SDK：重试上限，可配置重试次数](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/alibaba-open-code-review-1152-20261225.svg)

来源为项目发布说明和 README。

阿里巴巴开源代码评审工具 1.15.2 更新了 PR 关闭后的任务处理和工作进程预算检查。

阿里巴巴开源的 Open Code Review 12 月 25 日发布 1.15.2。维护者修复了 PR 关闭或合并后仍排队的检查与评审任务，并在工作进程等待结束后重新检查 token 预算。版本还加入 SDK 重试上限配置，以及包含 OCR 健康检查的 DeepSeek Harness 支持。

项目 README 将其介绍为源自阿里巴巴内部的代码评审助手，使用 Git 差异与文件搜索生成行级评审意见。内部使用背景来自项目维护者的说明，无法据此判断新版本已在所有团队部署。接入团队仍需用自己的代码库验证误报、漏报和运行开销。

分类：开源；状态：版本已发布；原文日期：2026-12-25。

来源：[Alibaba Open Code Review](https://github.com/alibaba/open-code-review/releases/tag/v1.15.2)
来源：[Alibaba Open Code Review](https://github.com/alibaba/open-code-review)

## GitHub 今日关注

采集时间：2026-12-26 09:05 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 950 stars today · 18,075 total Stars · 2,564 forks
2. [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) · 2,375 stars today · 77,660 total Stars · 3,225 forks
3. [google-gemini/demolab](https://github.com/google-gemini/demolab) · 870 stars today · 10,205 total Stars · 637 forks
4. [alibaba/open-code-review](https://github.com/alibaba/open-code-review) · 469 stars today · 61,272 total Stars · 4,738 forks
5. [mlflow/mlflow](https://github.com/mlflow/mlflow) · 69 stars today · 30,312 total Stars · 6,845 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**Thysrael/Horizon**：按项目说明，收集新闻并生成中英文每日简报。 适合：适合希望自行部署新闻汇总流程的读者，来源质量仍需人工核对。 项目原始资料：[项目文档](https://github.com/Thysrael/Horizon)。

**alibaba/open-code-review**：读取 Git 差异并结合代码搜索生成行级评审意见。 适合：适合需要在代码评审中试用自动化建议的团队。 项目原始资料：[项目文档](https://github.com/alibaba/open-code-review)。

**历史归档**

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
