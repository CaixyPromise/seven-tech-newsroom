# Seven Tech Newsroom

每天五分钟，读有来源的 AI / 科技新闻，查看独立标时的数据观察。

[访问网站](https://caixypromise.github.io/seven-tech-newsroom/) · [RSS](https://caixypromise.github.io/seven-tech-newsroom/feed.xml) · [源码仓库](https://github.com/CaixyPromise/seven-tech-newsroom) · [作者主页](https://github.com/CaixyPromise) · [运行说明](OPERATIONS.md)

最近一期：2026-12-31。共 48 期、352 条独立记录；按实际发布状态与来源标时。

**最新数据快照**：2026-12-31 08:00 UTC+8；OpenRouter 页面标记数据截至 2026-12-30。该日期不定义榜单窗口；本轮统计最近 24 个完整小时（2026-12-30 00:00 至 2026-12-31 00:00 UTC）。

| 观察项 | 最新观测 | 范围 |
| --- | --- | --- |
| 模型基本费估算 | $0.001 · DeepSeek V4.1 Flash 1017 | 7 个选定模型，10K 输入 + 2K 输出 Token |
| 平台单日用量 | 约 20.6T Token · DeepSeek V4.1 Flash 1214 | OpenRouter 页面标记 2026-12-30 的公开日榜 |
| 开源关注 | 191,973 Stars · ollama/ollama | 本站固定跟踪的 6 个项目 |
| 文本模型下载 | 25,015,455 · openai-community/gpt2 | HF 文本生成类，近 30 日滚动量 |

来源：[OpenRouter 模型目录](https://openrouter.ai/api/v1/models)、[OpenRouter 日榜](https://openrouter.ai/rankings?view=day)、[GitHub Repository API](https://docs.github.com/en/rest/repos/repos#get-a-repository)、[Hugging Face Hub](https://huggingface.co/docs/hub/en/api)。OpenRouter 日榜数据按 CC BY 4.0 署名。

## 最新一期 · 2026-12-31

**千问更新图像编辑，开源工具扩展智能体运行能力**

千问推出图像模型 3.5；Qwen Code、Roboflow 与 Docker Agent 更新。医院物流和 GPU 算力合同也有新进展。

每日精选，第 048 期。收录范围：2026-12-30 08:00 之后至 2026-12-31 08:00（Asia/Singapore）。
实际首次整理：2026-12-31 08:51 UTC+8。

## 本期讲透

### Qwen-Image-3.5 支持多图编辑，百轮一致性仍待验证

![参考图、连续编辑与国际价格。单次输入：最多 10 张，参考图可包含人物、物品和场景；连续编辑：默认关闭，开启后与 force_rgba 互斥；国际服务：$0.012 / 1K，输出每张；输入另计 $0.008 / 张](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/qwen-image-35-launch-20261230.svg)

参考图与功能来自千问；价格为百炼国际服务标价。连续百轮为厂商演示。

千问发布图像生成与编辑模型 Qwen-Image-3.5，单次最多接收 10 张参考图。百炼文档列出多轮编辑开关和按图计费的国际服务价格。

千问团队 12 月 30 日发布 Qwen-Image-3.5，提供文字生成图片、参考图生成和多轮编辑。团队称，模型可在超过 100 轮修改中保持未编辑区域的细节，并支持单次输入最多 10 张参考图。

阿里云百炼的国际服务价格表列出，每张输入图 0.008 美元，1K 和 2K 输出分别为每张 0.012 美元和 0.024 美元。接口文档说明，连续编辑时要把上一轮结果作为参考图传回；用于保持画面一致的 consistent_edit 默认关闭，开启后不能同时启用强制透明输出的 force_rgba。

The Next Web 引述了 Arena 的单图编辑比较，也指出千问尚未公布衡量百轮画面漂移的测试。单次编辑的偏好比较无法直接证明连续修改的稳定性。需要批量制作素材的团队仍应按实际图片和修改步骤评估效果及累计费用。

**相较之前，变化在哪里？** 百炼接口文档中，3.0 系列支持 1 至 3 张参考图，3.5 将上限提高到 10 张，并增加专用的 consistent_edit 开关。

**现在谁能用？** 使用 QwenCloud 或阿里云百炼的开发者可按服务开放范围调用，适合评估商品图、海报等需要连续修改的流程。

**还有什么没验证？** 百轮像素一致性是团队的演示主张；独立偏好榜不能验证连续百轮的稳定性。接口的 consistent_edit 默认关闭，且不能与 force_rgba 同时开启。

分类：模型；状态：服务已上架，性能为厂商主张；原文日期：2026-12-30。

来源：[Qwen 官方博客](https://qwen.ai/blog?id=qwen-image-3.5)
来源：[阿里云百炼接口文档](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/qwen-image-generation-and-editing-api-reference)
来源：[阿里云百炼价格表](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/model-pricing)
来源：[New AI Models 发布记录](https://newaimodels.org/ai-models-with-api-access)
来源：[The Next Web](https://thenextweb.com/news/alibaba-qwen-image-ai-editing-model)

## 精选快讯

### 1. Qwen Code 0.35 增加运行资源管理和消息立即发送

![资源与会话管理更新。本地服务：运行资源列表，可搜索、排序和释放空闲资源；托管会话：立即发送，可中断当前模型流处理排队消息；桌面版：托盘任务中心，关闭或更新时保护活动工作](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/qwen-code-035-20261230.svg)

功能范围来自 CLI 与桌面版发布说明。Swarm 默认为关闭的实验功能。

Qwen Code 0.35.0 为本地服务增加运行资源管理，并允许托管智能体会话立即发送排队消息。桌面版同时增加托盘任务中心。

Qwen Code 12 月 30 日发布 0.35.0。新版在本地服务状态页加入运行资源列表，可搜索、排序和释放空闲运行资源；托管智能体会话也增加立即发送或全部立即发送，能中断正在进行的模型流来处理排队消息。

同日的桌面版 0.35.0 加入托盘任务中心，并在关闭或更新时保护进行中的工作。该版本还提供默认关闭的实验性 Swarm 编排，使用前需要启用对应设置。

分类：开源；状态：版本已发布；原文日期：2026-12-30。

来源：[Qwen Code 发布说明](https://github.com/QwenLM/qwen-code/releases/tag/v0.35.0)
来源：[Qwen Code 桌面版发布说明](https://github.com/QwenLM/qwen-code/releases/tag/desktop-v0.35.0)

### 2. Roboflow Inference 1.12.1 增加 WebRTC 会话与图像变换追踪

![旋转框如何回到原图。处理：图像变换，翻转、缩放、旋转或裁剪；预测：旋转目标框，预测结果携带变换信息；映射：原图坐标，将目标框映射回原始图像](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/roboflow-inference-1121-20261230.svg)

依据维护者对图像变换追踪的说明；示意流程不代表性能数据。

Roboflow Inference 1.12.1 为旋转框保留回到原图的变换信息，并让新服务器可选开启 WebRTC 会话。

Roboflow 12 月 30 日发布 Inference 1.12.1。新版让旋转目标框携带返回原图的变换信息，覆盖翻转、缩放、旋转和裁剪等处理；工作流的 Mistral 视觉语言模块 @v3 加入 Mistral 5 Nano 与 Flash。

新 Inference Server 可以通过接口启动 WebRTC 会话，维护者说明该功能默认关闭，需设置 WEBRTC_WORKER_ENABLED=true。版本还修复灰度视频在 WebRTC 路径下无法显示的问题。

分类：开源；状态：版本已发布；原文日期：2026-12-30。

来源：[Roboflow Inference 发布说明](https://github.com/roboflow/inference/releases/tag/v1.12.1)

### 3. Docker Agent 1.175 内置目录加入 DropRouter 等服务

![供应商与会话通知。服务目录：列举 4 家，DropRouter、GMI Cloud、SparkRay、Sidehop；ACP 工具更新：实时输出，工具运行时发送更新通知；会话通知：警告与回退，需要客户端支持对应通知](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/docker-agent-11750-20261230.svg)

功能来自 Docker Agent 发布说明，通知需要客户端支持。

Docker Agent 1.175.0 把 DropRouter 等兼容 OpenAI 的服务加入内置目录，并在 ACP 通知中传送实时工具输出。

Docker Agent 12 月 30 日发布 1.175.0，内置供应商目录加入 DropRouter、GMI Cloud、SparkRay 和 Sidehop 等服务。发布说明将这四家列为兼容 OpenAI 接口的服务。

支持相应 ACP 通知的客户端现在可在工具运行时接收输出，并收到会话警告或模型回退提示。新版还允许 ACP 重连时调整工作区根目录的顺序，并修复部分 RAG 处理问题。

分类：开源；状态：版本已发布；原文日期：2026-12-30。

来源：[Docker Agent 发布说明](https://github.com/docker/docker-agent/releases/tag/v1.175.0)

### 4. Deliverz.AI 推出物流智能体，操作需人工确认

![查询与人工确认流程。查询：运营数据，读取获授权的实时与历史记录；准备：生成请求，根据自然语言准备配送操作；确认：人工确认，首版操作需要人员确认](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/deliverz-quailo-20261230.svg)

来自公司对首版的描述；9,000 多次配送属于此前的底层平台。

Gix 宣布旗下 Deliverz.AI 推出 Quailo AI，可查询物流数据并准备待确认的操作。公司称其底层平台此前已在 Sheba 医疗中心使用。

Gix Internet 12 月 30 日宣布，旗下 Deliverz.AI 推出 Quailo AI。该功能接入现有物流调度平台，允许获授权的人员用自然语言查询实时或历史数据，并准备配送请求供人工确认。

公司称，底层平台此前在 Sheba 医疗中心支持了超过 9,000 次内部配送。这个数字来自新功能推出前的记录，不能视为 Quailo AI 的使用量。首版操作需人工确认，部署取决于站点启用、权限及适用的数据处理审批。

分类：产品；状态：公司宣布推出，按站点启用；原文日期：2026-12-30。

来源：[Gix Internet 公告](https://www.globenewswire.com/news-release/2026/12/30/3428497/0/en/gix-internet-subsidiary-deliverz-ai-introduces-its-first-agentic-ai-for-physical-operations-in-hospitals-and-industrial-campuses.html)

### 5. Sharon AI 公布 10.6 MW GPU 算力合同，预付款尚属约定

![容量、期限与付款约定。算力容量：约 10.6 MW，GPU 计算容量；合同期限：4.75 年，合同总值约 9.2 亿美元；预付款：25%，约 2.3 亿美元，须由客户预付](https://caixypromise.github.io/seven-tech-newsroom/assets/visuals/sharon-ai-gpu-contract-20261230.svg)

金额来自公司公告；预付款为合同约定，公告未确认到账。

Sharon AI 宣布与一家美国 AI 公司签订 4.75 年算力协议，涉及约 10.6 MW，合同总值约 9.2 亿美元。

Sharon AI 12 月 30 日宣布，与一家未具名的美国 AI 公司签订 GPU 算力协议，期限为 4.75 年，涉及约 10.6 MW 容量。公司称合同总值约 9.2 亿美元，按期限平均每年约 1.93 亿美元。

按公告，客户须预付合同金额的 25%，约 2.3 亿美元；Sharon AI 预计将款项用于偿还为相关集群融资的高级债务。公告未称这笔预付款已经到账，合同总值也不等于已确认收入。

分类：基础设施；状态：公司宣布签约；原文日期：2026-12-30。

来源：[Sharon AI 公告](https://www.prnewswire.com/news-releases/sharon-ai-signs-us920-million-gpu-contract-for-10-6-mw-over-4-75-years-302976349.html)

## GitHub 今日关注

采集时间：2026-12-31 08:00 UTC+8。数值沿用 GitHub 页面原样显示的 “stars today” 标签，不宣称为北京时间滚动 24 小时数据。

1. [cursor/plugins](https://github.com/cursor/plugins) · 2,574 stars today · 32,611 total Stars · 3,445 forks
2. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 2,326 stars today · 14,737 total Stars · 1,188 forks
3. [mattpocock/skills](https://github.com/mattpocock/skills) · 1,689 stars today · 362,352 total Stars · 30,640 forks
4. [OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM) · 495 stars today · 46,671 total Stars · 5,283 forks
5. [pbakaus/impeccable](https://github.com/pbakaus/impeccable) · 1,065 stars today · 133,977 total Stars · 8,202 forks

榜单来源：[https://github.com/trending?since=daily](https://github.com/trending?since=daily)。

**cursor/plugins**：Cursor 官方插件仓库包含插件清单、技能、规则和 MCP 配置。 适合：适合核对 Cursor 插件的目录结构和编写示例。 项目原始资料：[项目文档](https://github.com/cursor/plugins/blob/main/README.md)。

**0x0funky/agent-sprite-forge**：项目提供让编码智能体生成二维游戏角色、动作和地图的技能。 适合：适合制作可在浏览器试玩的二维游戏素材原型。 项目原始资料：[项目文档](https://github.com/0x0funky/agent-sprite-forge/blob/main/README.md)。

**历史归档**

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
