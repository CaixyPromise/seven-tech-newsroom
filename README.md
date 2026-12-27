# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-27。共 44 期、327 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-27 08:59 UTC+8；OpenRouter 日榜另截至 2026-12-26 UTC。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.001 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 16.7T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 2026-12-26 UTC 公开日榜 |
| 开源关注 | 191,525 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 26,549,700 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-27

**机器人智能体公开强化学习权重，评测工具扩展配对比较**

OpenMOSS 公布机器人智能体权重与模拟成绩，gBench 更新评测工具，开源项目和安全平台也有新发布。

每日精选，第 044 期。收录范围：2026-12-26 09:00 至 2026-12-27 09:00（Asia/Singapore）。
实际首次整理：2026-12-27 09:08 UTC+8。

## 本期讲透

### OpenMOSS 释出 ETA-RL-27B，公开机器人任务强化学习权重

![VLABench 五赛道未见任务成功率。基座 Step 0：23.89%，59 / 247 次有效试验；RL 436：76.00%，190 / 250 次有效试验](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/openmoss-eta-rl-27b-20261226.svg)

OpenMOSS 报告的 BF16 Clean MCP 结果，基座 59/247，检查点 190/250。有效试验数不同。

OpenMOSS 发布 27B 多模态机器人智能体的 BF16 检查点，并披露模拟任务成绩及真实机器人部署限制。

OpenMOSS 12 月 26 日在 Hugging Face 发布 ETA-RL-27B 的完整 BF16 权重。模型从 Qwen3.8-27B 微调而来，使用可验证奖励的端到端强化学习，发布的是第 436 步检查点。它接收多视角 RGB 或 RGB-D 图像和机器人本体状态，通过 Clean MCP 接口与任务环境交互。

团队在模型卡中披露了六个模拟基准、438 项任务的结果，2,190 次有效试验中有 1,736 次成功，约为 79.27%。在另列的 VLABench 官方五赛道未见任务测试中，基座模型为 59/247，检查点为 190/250。两组有效试验数不同，成绩由团队在 BF16 和统一接口下测得。

有能力运行 BF16 多模态模型、并能接入 Clean MCP 的机器人研究团队现在可以下载八个分片进行模拟验证。模型卡指出，长程、密集接触和高精度操作仍有困难。公开结果尚不能保证实机或量化版本的表现，真实机器人部署仍需独立安全边界和人工监督。

**相较之前，变化在哪里？** OpenMOSS 公开从 Qwen3.8-27B 微调的 BF16 第 436 步检查点及模拟评估结果。

**现在谁能用？** 具备 BF16 推理资源并能通过 Clean MCP 连接模拟环境的机器人研究团队可下载权重验证。

**还有什么没验证？** 公开数字来自团队模拟评估，基座和检查点的有效试验数不同。实机和量化版本的表现仍需单独验证。

分类：模型；状态：权重已公开，成绩为团队模拟评估；原文日期：2026-12-26。

来源：[OpenMOSS Team](https://huggingface.co/OpenMOSS-Team/ETA-RL-27B)
来源：[OpenMOSS Team](https://github.com/OpenMOSS/OpenETA)

## 精选快讯

### 1. Google DeepMind gBench 0.8.0 加入配对比较与评测恢复

![评测记录与比较工具。配对比较：McNemar，二元得分使用精确检验；区间估计：95% Wilson，写入运行摘要和 CSV；断点恢复：逐样本记录，从保存的 traces 恢复](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/gbench-080-20261226.svg)

以 0.8.0 发布说明为准。部分新增套件仅列名。

gBench 新版提供配对运行比较、断点恢复和只读 MCP 接口，同时扩展评测目录。

Google DeepMind 12 月 26 日发布 gBench 0.8.0。新版的运行比较支持对二元得分使用精确 McNemar 检验，汇总结果增加 95% Wilson 区间。被中断的评测可以从已保存的逐样本记录恢复。

版本还加入 BBEH、FACTS Grounding v2 等评测入口，并把 TruthfulQA 切换为作者提供的 790 道双选题。发布说明将 Perception Test 和 TruthfulQA MC 标为仅列名的套件，接入前需查看各自说明。只读 MCP 服务可向客户端提供已完成的运行与比较结果。

分类：研究；状态：版本已发布，部分套件仅列名；原文日期：2026-12-26。

来源：[Google DeepMind](https://github.com/google-deepmind/gbench/releases/tag/v0.8.0)

### 2. zerolang 0.18.2 扩充跨架构例程与 ELF 工具

![例程目录与验证入口。wasm32：GEMM 等，新增 RMSNorm、softmax 和 Q4_K 点积；原生架构：x86-64 / AArch64，目录分别扩充原生例程；验证工具：verify-elf，验证独立 ELF 与 .hex 镜像](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/zerolang-0182-20261226.svg)

条目来自 0.18.2 发布说明，例程支持范围按架构区分。

zerolang 更新 x86-64、AArch64 和 wasm32 例程目录，并加入反汇编、跟踪和 ELF 验证工具。

Vercel Labs 的 zerolang 12 月 26 日发布 0.18.2，扩展 x86-64、AArch64 和 wasm32 的例程目录。发布说明列出的 wasm32 新增内容包括 GEMM、RMSNorm、softmax、flash attention 和 Q4_K 点积。

开发者还可以使用新增的反汇编、ELF 跟踪和差异测试命令，或通过 verify-elf 验证独立 ELF 与十六进制镜像。各架构支持的例程不同，目录中的验证状态也应按具体例程查看。

分类：开源；状态：版本已发布；原文日期：2026-12-26。

来源：[Vercel Labs](https://github.com/vercel-labs/zerolang/releases/tag/v0.18.2)

### 3. LobeHub 2.3.12 切换 Hono 服务并开放 MCP 入口

![服务与智能体管理变化。应用服务：Hono，移除 Next.js 服务；客户端接入：/mcp，支持 API Key 或 OAuth；技能版本：最近 100 版，每次写入发布一个版本](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/lobehub-2312-20261226.svg)

数据来自 2.3.12 官方发布说明。

LobeHub 2.3.12 由 Hono 提供应用服务，增加 MCP 入口和记忆、技能管理控制。

LobeHub 12 月 26 日发布 2.3.12，应用改由 Hono 服务提供，移除了 Next.js。部署的 MCP 客户端可以连接 /mcp，使用 API Key 或通过 OAuth 登录用户账户。

新版允许显式添加、更新和删除上下文、偏好与活动记忆。技能库每次写入都会发布版本，保留最新 100 个版本。需要远程查看设备的用户还可按发布说明连接另一台 Mac、iOS 模拟器或 Android 手机。

分类：产品；状态：版本已发布；原文日期：2026-12-26。

来源：[LobeHub](https://github.com/lobehub/lobehub/releases/tag/v2.3.12)

### 4. GitHub 扩展密钥扫描，加入 Anthropic 与 Baseten 类型

![检测与保护的适用范围。检测：Anthropic / Baseten，新增凭据类型进入扫描范围；推送保护：Anthropic OAuth，启用后默认阻止三类凭据；伙伴通知：Baseten，公开仓库发现密钥时通知合作方](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/github-secret-scanning-anthropic-baseten-20261226.svg)

来源为 GitHub 更新日志，推送拦截要求先启用 push protection。

GitHub 增加 Anthropic OAuth 凭据和 Baseten API Key 等检测，启用推送保护的仓库可默认拦截指定 Anthropic 凭据。

GitHub 12 月 26 日宣布扩展 Secret scanning 检测范围，新增 Anthropic OAuth 令牌和客户端密钥、Baseten API Key，以及 LogicMonitor 和 Stone Pagamentos 的凭据类型。公开仓库发现 Baseten API Key 时，GitHub 会通过合作伙伴计划通知 Baseten。

对于已经启用 push protection 的仓库，Anthropic OAuth 访问令牌、刷新令牌和客户端密钥进入默认阻止范围。更新对公开仓库免费提供，组织拥有的私有和内部仓库需使用 GitHub Secret Protection。

分类：治理；状态：检测更新已推出；原文日期：2026-12-26。

来源：[GitHub](https://github.blog/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/)

### 5. PR Arena 更新公开 PR 样本，合并率仍受选择偏差影响

![公开 PR 快照的统计口径。Codex：91.26%，9,260,710 / 10,147,807 已合并；Copilot：95.75%，1,593,201 / 1,663,946 已合并；统计范围：非草稿 PR，不含草稿，按 GitHub 搜索条件统计](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/prarena-public-pr-snapshot-20261226.svg)

项目公开搜索快照，合并比例受任务与人工选择影响。

PR Arena 12 月 26 日刷新公开 GitHub PR 统计，展示编程智能体关联的待审与已合并数量。

PR Arena 12 月 26 日更新公开 PR 统计快照。项目记录的 Codex 关联非草稿 PR 为 10,147,807 条，其中 9,260,710 条已合并，合并比例为 91.26%。同一快照中，Copilot 为 1,593,201 条已合并，占 1,663,946 条非草稿 PR 的 95.75%。

这些数字来自项目按 GitHub 搜索条件统计的公开 PR。不同智能体创建草稿和正式 PR 的习惯不同，项目因此只对非草稿 PR 计算合并比例。仓库筛选、人工审查和任务难度都可能影响结果，不能把合并比例直接当作受控评测的任务成功率。

分类：研究；状态：公开统计快照已更新；原文日期：2026-12-26。

来源：[PR Arena](https://github.com/aavetis/PRarena/commit/7a244f74bafc3521a2bccf92ed8cd637390ea891)
来源：[PR Arena](https://github.com/aavetis/PRarena/commit/59b2e919956a11227eae86fb069cd617f21be556)

更正：2026-12-27T06:09:59.544424+00:00 · 第5条快讯原将 Copilot 已合并 PR 数误写为 1,663,201，现更正为 1,593,201。分母与合并比例不变。

## GitHub 今日关注

采集时间：2026-12-27 09:00 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 1,276 stars today · 19,618 total Stars · 2,706 forks
2. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 512 stars today · 8,047 total Stars · 771 forks
3. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · 1,299 stars today · 173,010 total Stars · 17,954 forks
4. [google/or-tools](https://github.com/google/or-tools) · 207 stars today · 15,320 total Stars · 2,677 forks
5. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) · 1,380 stars today · 12,914 total Stars · 1,188 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**Thysrael/Horizon**：聚合并筛选 RSS、Hacker News 和 GitHub 等来源，生成中英文每日简报。 适合：适合需要自托管新闻聚合与双语简报的团队。 项目原始资料：[项目文档](https://github.com/Thysrael/Horizon)。

**nextlevelbuilder/ui-ux-pro-max-skill**：为编程助手提供跨平台界面设计和设计系统建议。 适合：适合在多端界面设计与实现时复用设计指导。 项目原始资料：[项目文档](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)。

**历史归档**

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
