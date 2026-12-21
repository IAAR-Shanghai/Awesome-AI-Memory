# 论文收录规则 / Paper screening policy

Policy version: **2026-12-21**

## 标题与摘要入口门槛

先检查 arXiv 官方标题和摘要，再判断核心贡献。新增收录必须同时通过以下两道门槛：

1. **明确的记忆主题信号**：标题或摘要至少一处出现独立单词 `memory` 或 `memories`（忽略大小写，允许 `long-term memory`、`memory-based` 等写法）。两者都没有时，默认 `exclude`，不进入本轮收录；仅有正文提及、方法名称中的拼接字符或我们自行撰写的介绍不能补足这一条件。
2. **记忆是核心研究问题**：标题或摘要须明确说明研究的是语言/多模态语言模型或其智能体的记忆机制、记忆能力或专门的记忆评测。出现单词本身不代表相关：背景介绍、相关工作、附带模块、显存/硬件缓存，以及泛泛的“提升记忆”，均不构成收录依据。

`experience`、`skill`、`history`、`retrieval`、`retention`、`memorization`、`forgetting`、`continual learning` 等相邻词可用于召回，**不能替代上述入口条件**。不得把一般持续学习、微调、经验复用或长上下文工作自行解释成 Memory 论文。流程技能、模型内部机制、安全、理论、负结果与综述同样适用，不设自动例外。

标题/摘要缺失或无法核验时标 `hold`；已核验但没有记忆主题信号时标 `exclude`。若发现特殊候选，只能留在排除/待核验记录中，由维护者明确重新决定范围，自动更新不得自行豁免。阅读正文用于核实已具备主题信号的候选，不用于从相邻论文中寻找收录理由。

## 核心范围

通过标题/摘要入口门槛后，只收录以以下对象为**核心研究问题**的论文；关键词命中不能作为充分的收录理由。

1. **Agent Memory**：语言模型或多模态语言模型智能体的语义、情节、长期、共享或流程记忆。论文必须具体研究记忆的形成、写入、组织、召回、更新、压缩、遗忘或治理，不能只是系统中附带一个 memory 模块。
2. **语言模型内部记忆机制**：参数、隐状态、循环状态或注意力中的信息存储、保持、寻址、召回、干扰或遗忘。须有明确的语言模型研究对象、实验或直接针对语言模型的理论分析；不设置任意参数规模门槛。
3. **上述记忆的专门评测、安全研究或综述**：其研究问题必须直接针对记忆能力或记忆生命周期。负结果和理论工作可以收录，但须通过下述证据门槛；纯概念、观点和倡议不进入自动收录。

## 精选准入：贡献、证据、正文三道硬门槛

通过入口和范围检查后，还须同时满足以下要求。**相关不等于值得收录；证据不足不能靠介绍文案补足。** 不设最低篇数或机械名额，不以作者、机构、引用量或会议级别代替证据。

1. **独立的记忆贡献**：指出具体的新记忆机制、生命周期方法、诊断发现或专门评测贡献，列出最接近的已有工作及实质差别。贡献应能帮助读者理解或改进记忆本身。仅把现成记忆库、RAG、历史拼接、场景图、技能库或压缩组件用于新应用，换任务/模型/名称，或组合多个现成模块，不足以入库。具身、长视频、GUI、代码和多智能体应用执行同一标准；模型报告中附带记忆模块也不例外。
2. **可以归因于记忆的证据**：经验研究必须有直接针对记忆的对照/消融或干预，以及适用的强记忆基线（或机制研究中的合理参照），交代控制了什么、测试条件、实际数字及限制。只有整套系统相对弱基线的总分提升，或同时改变规划器、模型、训练、工具而无法分离记忆作用，不通过。少量演示、主观有用性、营销结果或一个玩具例子不足以支撑一般性结论；证据须在与主张相称的独立任务/条件、重复试验或敏感性分析中成立。负结果同样按实验设计而非正向涨分判断。
3. **正文核实**：每篇新增至少阅读与记忆贡献直接相关的方法、实验/分析、局限章节；理论读定义、假设、证明，综述读检索/纳入方法和综合分析。记录具体章节、表/图/定理/页码、正文原文引文、官方正文链接及 SHA-256。**仅摘要阅读不得 include**，PDF 下载、页数解析也不算正文核验。正文可用于否定或确认入口判断，不可补造标题/摘要中不存在的核心记忆主题。

证据类型必须明确选一种，不得为了逃避实验要求把系统提案改标理论或综述：

- `empirical`：方法、模型、系统、数据集/基准、安全、机制实验及负结果。专门评测须证明测到的是记忆能力，交代泄漏/干扰因素控制、强基线及有区分度的分析；纯数据规模不够。
- `theoretical`：有明确形式化命题、假设、可定位证明，以及与语言模型记忆的直接映射和适用边界。类比、设想、设计宣言不算理论证据。
- `systematic_review`：面向记忆的系统性综述，交代可核验的检索范围、检索/纳入方法、覆盖情况，并提供超出论文列表的比较框架、证据综合或缺口分析。新闻盘点、立场文章、白皮书和叙述性展望不通过自动收录。

缺少这些证据但有具体可补核来源时 `hold`，写明待补章节、实验或版本；明确只是应用集成、无独立贡献或正文确认验证不足则 `exclude`。不把所有边界候选一律转成 hold，不因赶进度降低标准或批量套模板。

## 精选价值与可核验性（2026-12-21 加严）

以上条件是必要条件，**通过相关性和消融检查并不自动入库**。新增还必须通过以下门槛；同样适用于尚未发布的候选，旧的暂定 include 不能直接沿用。

1. **值得单独保留的增量**：对照最接近的已收录论文及已有工作，回答“读者从这篇还能学到什么新的记忆机制、可靠结论或评测能力”。核查 README 和历史记录，保存最接近工作的可访问论文链接及具体比较。仅增加模块、调阈值、换模型/场景、扩大数据量、小幅总分改善或重述已知失败，不足以自动收录；几项小改动叠加也不等于独立价值。新机制、足以改变已有认识的诊断/负结果、能识别既有评测遗漏的能力、或有明确新综合结论的系统综述，才有精选价值。不得仅用“首次”“显著”“更全面”等作者用语作为判断。
2. **归因和稳健性必须同时成立**：经验论文既要有记忆专门对照，又要有独立的稳健性证据。方法论文须与最接近且有竞争力的适用方法作可比比较，核查模型、信息访问、训练数据、token/计算预算及评测口径；不能用只去掉 memory 的弱对照替代。报告实际控制和剩余混淆，不能将不公平条件下的涨分归因于记忆。稳健性须来自重复运行/不确定性估计、独立数据或条件、或针对核心机制的敏感性验证，并定位具体结果；单次小样本、只挑最优结果、误差范围内小增益且无其他实质发现，不入库。专门评测/安全/机制诊断可用适合其问题的参照，但必须验证目标现象、排除替代解释并限定适用范围，不能因不适用排行榜而豁免稳健性。还须交代准确率、成本、延迟、存储或覆盖率等与主张相关的代价；牺牲覆盖率得到的提升不能写成普遍改进。不要求所有模型都涨分，也不以固定涨分比例、模型尺寸或任务数代替科学判断。
3. **关键结论必须可复查**：用一条简明价值结论和一份紧凑证据记录串起“最接近工作 → 具体增量 → 决定性结果/证明/综合分析 → 限制”，均可定位到实际读过的公开原文。核心实验设置、比较口径或支撑结论的数据缺失，摘要/正文数字冲突未解决，或只能依赖宣传材料、私有演示和不可访问附录时，不能自动 include。存在明确待补来源则 hold 并列出缺什么；正文已确认贡献或验证不足则 exclude。不能把关键材料没读完写成证据缺失，不能靠不断扩写介绍为边界论文寻找收录理由。代码开源不是一刀切条件，也不要求复跑全部实验；公开论文必须足以核清其实际主张。

为降低校验成本，保持完整召回与逐篇标题摘要判断，在初筛中明确的应用集成、重复结论或无独立价值候选直接 exclude，不下载全文求“补救”。仅有潜在精选价值的候选进入正文核验。必要正文仍不支持收录时及时结束审查，留下具体排除依据。不能设置机械名额、用工作量替代质量判断或漏掉检索窗口；零新增完全正常。

新增 include 的 `curation_evidence` 为紧凑对象，必填 `selection_value`（值得单独保留的具体结论）、`closest_reference_url`（实际核对的最接近论文链接）、`incremental_value`（相对该工作的实质增量）、`decisive_evidence_locator`（关键表/图/定理/综合分析位置）、`verification_status: verified`。这些字段可引用 admission_evidence 中已记录的具体内容，无须重复长篇描述。`verified` 表示关键证据已读且一致，不代表独立复现。经验论文的 admission_evidence 额外必填 `comparison_fairness`（条件匹配及剩余混淆）、`robustness_evidence`（独立稳健性结果及定位）、`tradeoffs`（代价和适用边界）。机械字段检查只阻止缺项，不能证明增量、稳健性或可核验性真实成立。

## 流程技能的额外门槛

技能复用仅在它是**经验形成的持久流程记忆**时收录：交代经验来自哪里、保存什么、如何跨任务或会话取用，以及如何验证、维护或更新。贡献必须落在这一记忆过程上。

- 可收录：从执行结果提炼可复用经验，研究适用范围、检索、冲突、更新、退役或经验污染。
- 不收录：静态技能包、提示词搜索/优化、工具路由、训练课程、策略蒸馏或一般自演化系统，仅因用了 skill bank、memory、experience 等名称就归为记忆。
- 上述条件仍须通过标题/摘要入口门槛；不能因为存在经验库或技能生命周期就自动收录。

## 明确排除

- 纯视觉骨干、视觉世界模型、低层机器人控制、SLAM 几何建图，以及没有语言模型记忆证据的通用循环网络。
- 仅优化吞吐、显存、硬件缓存或 KV 传输的工作；若研究语言模型的内容保持和召回机制，则按核心范围单独判断。
- 通用 RAG、搜索、规划、长上下文、个性化、安全或智能体基准，未把记忆作为核心研究问题。
- 单纯奖励/可靠性分数、路由统计或优化器状态；名称含 memory 不等同于语义、情节或流程记忆。
- 仅声称“未来可迁移到 LLM”的相邻领域工作。

多模态与具身不是自动排除条件：高层语言模型智能体持续积累并召回情节/语义记忆可以收录；纯视觉的 VisionHOPE 不可以。

## 证据与人工判断

每篇候选须核验官方标题、摘要、arXiv ID、v1 时间、链接，并回答：**谁使用记忆？保存什么？如何存取/维护？记忆为什么是核心贡献？用什么实验、分析或论证支持？**

- `include`：通过标题/摘要入口门槛，直接相关，以上问题有具体来源支持。记录官方原始 `abstract`、来自标题或摘要且含 `memory`/`memories` 的原文片段 `memory_focus_quote`，以及说明该片段为何体现核心研究问题的 `memory_focus_reason`。不能引用自己生成的摘要作为主题证据。
- `exclude`：明确不符合，记录逐篇原因。
- `hold`：对象、机制或证据不清楚；暂不进入 README。必要时读正文相关部分，再决定，不能靠猜测补齐。
- 如只阅读摘要，写 `reading_scope: abstract`，只能用于 exclude/hold；新增 include 必须为 `abstract_and_selected_sections` 或 `full_text`，均须列出 `sections_read`。只有实际全文阅读才能写 full_text。不得把 PDF 下载或摘要核验称为全文核验。
- 三条中英文介绍分别说明创新、方法、结果与限制。不要把作者的设想写成已验证结果。

### 新增 include 的结构化证据

保留原有字段，新增以下必填字段（检查器只验证结构与来源格式，人工必须核对真实性和充分性）：

- 顶层 `body_source_url`：对应同一 arXiv ID 的官方 `/html/` 或 `/pdf/` 链接，可带版本号；`body_source_sha256`：实际读取的原始 HTML/PDF 哈希；`sections_read`：实际阅读章节。
- `admission_evidence` 对象的通用字段：`kind`、`primary_memory_contribution`、`closest_prior_work`、`difference_from_prior_work`、`body_evidence_quote`、`body_evidence_locator`、`limitations`。引文应为正文原文，定位须能回查；最接近工作不能只写“已有方法”。
- empirical 额外字段：`memory_specific_comparison`、`strong_baseline`、`evaluation_setting`、`quantitative_result`、`evidence_adequacy_reason`。具体记录对照/干预、基线、数据和条件、数字、证据为何足以支撑该强度的结论。
- theoretical 额外字段：`formal_claim`、`assumptions`、`proof_locator`、`lm_memory_mapping`。
- systematic_review 额外字段：`search_protocol`、`coverage`、`synthesis`。此类型仅适用于 `memory_survey`；该 track 也不得改用 empirical/theoretical 逃避系统综述要求。

## 发布检查

新增条目必须在 `screening/YYYY-MM-DD-review.json` 中附上人工筛选记录。历史记录结构可参考 [早期复核记录](screening/2026-09-30-review.json)，但新增记录必须使用 `policy_version: 2026-12-21` 并补齐本页要求的 `abstract`、`memory_focus_quote`、`memory_focus_reason`。保留历史记录原样，不应仅改版本号使旧结论通过新规则。

```sh
# 在仓库根目录运行；先 fetch 最新 main。
python3 scripts/check_screening.py --base origin/main --review screening/YYYY-MM-DD-review.json
# 编辑 README 前必须对已选论文数组（每项含 id）运行：
python3 scripts/check_screening.py --papers /absolute/path/papers.json --review screening/YYYY-MM-DD-review.json
python3 -m unittest discover -s tests -p 'test_screening.py'
python3 scripts/update_paper_count.py
git diff --check
```

检查器验证标题/摘要中的记忆词、原文片段归属、正文阅读及来源、分类证据字段、新增 arXiv ID、两种语言一致性、直接相关结论、流程记忆额外说明与历史排除记录。它**不代替人工语义判断**，也不自动把关键词匹配变成通过。此前 `exclude`/`hold` 的条目不能直接重新加入：必须附 `reassessment`，指向原记录的 `source_sha256`，提供新的来源/正文证据哈希及重新判断理由。保留原筛选记录，不能删除旧结论来绕过检查。

日期覆盖、分页、下载、去重、表格渲染与发布核验仍须完成；筛选规则收紧不代表可以缩短检索窗口。历史条目按批次复核，本次不声称已重审全库。

## English summary

New inclusions must first contain the standalone word `memory` or `memories` in the official arXiv title or abstract (case-insensitive). If neither contains it, exclude by default; adjacent terms, body-only mentions and generated descriptions cannot substitute. Missing or unverifiable metadata stays on hold. There are no automatic exceptions for skills, continual learning, forgetting, safety, theory or surveys.

Passing this lexical gate is necessary but insufficient: the title or abstract must make language-model/agent memory the central research question. Background mentions, incidental components and hardware memory do not qualify. Record the official `abstract`, a verbatim `memory_focus_quote` from the title or abstract containing the signal, and a concrete `memory_focus_reason`. Body reading verifies a candidate's claims; it must not manufacture relevance for a candidate outside this entry scope.

Within this entry scope, include papers whose central research question concerns (1) memory of language-model or multimodal-language-model agents, (2) storage, retention, addressing, recall, interference or forgetting inside language models, or (3) evaluations, security or surveys specifically about those mechanisms. Keywords never suffice as an inclusion reason.

Procedural skills qualify only as persistent memory formed from execution experience, with documented content, later reuse and a validation/maintenance lifecycle. Generic prompt optimization, static skill packages, routing statistics, policy training, pure vision/low-level robotics and hardware-only cache efficiency do not qualify. Embodied or multimodal work can qualify when high-level language-agent memory is central. Adjacent work is not admitted on speculative transfer value.

New admissions must additionally show a distinct contribution to memory itself relative to the closest prior work, sufficient memory-specific evidence, and verified body reading. Application integration, repackaging, whole-system gains without memory attribution, isolated demonstrations and promotional claims do not suffice. Do not use quotas, prestige or positive results as substitutes for evidence.

Abstract-only review cannot admit a paper. Read the relevant methods, evidence and limitations (definitions/proofs for theory; search and synthesis methods for reviews), retain an official same-ID body URL and SHA-256, and record a verbatim body quote with section/table/figure/theorem/page locator. Use the structured `admission_evidence` fields above. Empirical claims need memory-specific controls/interventions, a suitable strong baseline, concrete settings/results and evidence adequate to the claim. Theory needs formal claims, assumptions, proofs and a direct LM-memory mapping. Surveys must be systematic and offer evidence synthesis beyond a list; position papers, white papers and conceptual manifestos are excluded from automatic admission. Unknown but resolvable evidence stays on hold; clearly insufficient contributions/evaluations are excluded. Historical decisions remain historical, not silently upgraded to the new policy.

Record concrete evidence for the model/agent, stored content, memory operations, central contribution and evaluation or argument. Use `include`, `exclude`, or `hold`; unresolved candidates stay outside the README. Report the actual reading depth. Run the publication gate above, preserve prior exclusion records, and require new evidence for reassessment. The gate checks evidence records and prevents silent reintroduction; it does not automate scientific judgment.

From policy 2026-12-21, new and unpublished candidates must also demonstrate selection value beyond the closest existing work, with a checked paper link and decisive evidence locator in `curation_evidence`. Minor integration, narrow score improvements or repeated findings do not justify a separate entry. Empirical work needs both memory attribution and independent robustness evidence, fair competitive comparisons and explicit tradeoffs. Diagnostic, safety and evaluation work uses appropriate references and must rule out alternative explanations; it does not escape robustness requirements. Core claims must be checkable from accessible original evidence. Missing resolvable evidence stays on hold; confirmed insufficient contributions or validation are excluded. A verified record is not a replication claim. Screen out clearly inadequate candidates early without reducing retrieval coverage, and accept zero additions.
