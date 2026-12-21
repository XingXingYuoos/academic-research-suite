# 500 个公开案例：有条件的建议与可用范围

## 来源与阅读深度

本资料建立于 2026-10-25，保存可检索的逐案判断，不是永久训练。来源为[第三方公开原始 JSON 归档](https://github.com/qhjqhj00/iclr-openreview-reviews)，其声明快照日期为 2026-05-08。原论坛与 note 链接用于回查，不代表本次逐页读取了官网。

实际使用 ICLR 2022、2023 两年的完整取得文件，各取 250 个不同论文论坛，共 500。归档决定接收/拒稿各 250，有/无匹配同评审后续各 250，均是分层设计，不能推断总体接收率或策略成功率。覆盖八个粗领域；393 例由元数据推断领域，107 例来自原始领域字段，不是专家领域标注。

阅读深度是三个互斥层级：291 例基础摘录核读；187 例另查长段；22 例完整焦点分支。完整焦点分支不等于论文全文或论坛全部评审分支。未逐页核查 PDF，未独立复现实验或重建全部评分/编辑历史，未做独立双人标注。

- 19 例回退到公共作者帖，未必直接回答焦点评审。
- 8 例不足以评价实质争议回复：C071、C148、C276、C278、C279、C342、C414、C416。C148 没有实质异议，简短致谢本身不是缺点。
- 4 例匹配作者帖全部晚于决定：C237、C401、C414、C416，不能代替当时 rebuttal。上述两类合计涉及 10 篇。
- 无匹配后续只说明匹配范围，不代表认可、理解或别处无回复；也可能原评审正文有更新。
- 当前评分不是初始评分。少数明确变化来自评审文字，不能把变化归于某句话。
- 归档中的作者实验和修订陈述未经独立科学验证。单条建议不是对作者完整回复的质量判决。

数据：`cases.jsonl`；核查：`case-audit.json`；原始文件校验与来源：`source-manifest.json`。SHA256 只验证所记录本地文件一致性，不认证第三方完整性和真实性。本 skill 保存诊断与链接，未打包完整原论坛原始讨论文本；需要逐字核查时访问原记录，失败则明确限制。

## 可采用的模式

| 条件 | 可迁移做法 | 案例观察与边界 |
| --- | --- | --- |
| 误解影响了实验设置的理解 | 首句澄清真实设置，引用准确位置并简短解释 | [C077](https://openreview.net/forum?id=AgDwZa1AiJt)：两阶段蒸馏解释后，评审文字报告 5→6，仍拒稿；不能据此保证录用。 |
| 缺失比较影响结论 | 给能区分解释的对照、协议和真实结果 | [C251](https://openreview.net/forum?id=GUSf17i8RMZ)：补充更广比较背景，评审表示满意，仍拒稿；满意不等于整体结论成立。 |
| 原稿确有错误 | 说明错误、影响和修正；追踪后续更正 | [C142](https://openreview.net/forum?id=3jooF27-0Wy)：修正加速表述；[C224](https://openreview.net/forum?id=socffUzSIlx)：正面反馈后又承认数据准备/计数错误。 |
| 贡献或应用说得过宽 | 收窄到已验证范围，写真实局限 | [C340](https://openreview.net/forum?id=eZ-xMLuKPc)：报告删除缺乏支持的临床信任主张；[C407](https://openreview.net/forum?id=SMYdcXjJh1q)：承认跨架构证据缺失及较小效应。 |
| 不同模型变体被混淆 | 精确区分结构、信息来源和训练条件 | [C358](https://openreview.net/forum?id=nA5AZ8CEyow)：区分纯概念瓶颈与混合变体，修正主张范围。 |
| 只解决了一部分担忧 | 分开报告已回应与未解决问题 | [C456](https://openreview.net/forum?id=dpuAkczrTOt)：理论局限及针对性证据，文字报告 3→5，仍有异议；[C483](https://openreview.net/forum?id=S2N25rUM55l)：概念理解改善但实验覆盖仍有疑问。 |
| 请求的指标尚未完成 | 清楚标记状态，解释结论受到何种限制 | [C491](https://openreview.net/forum?id=TZG_XsO4x6y)：明确 FVD 未实现；不能把此例当作只说“没时间”即可解决问题。 |

相关性不是因果。论文质量、其他评审、修改内容、参与程度和 AC 决策均可能影响后续。适用建议由当前论文证据决定，不能照搬案例结论。

## 不应仿效的模式

- 仅反复说“论文已有”：若争议是比较协议，位置不是公平性证据。[C018](https://openreview.net/forum?id=WfvgGBcgbE7)的架构、训练和存储争议并未被表注引用解决。
- 把同轮数自动等同同预算：[C350](https://openreview.net/forum?id=AFH3FnBksHT)。跨切分结果也不能直接当可比基线：[C387](https://openreview.net/forum?id=JLR_B7n_Wqr)，最终接收不修复协议缺口。
- 用短程重复支持长程单次结果的稳定性：[C114](https://openreview.net/forum?id=X6D9bAHhBQ1)。证据必须对应实际主张。
- 用多次运行数量代替差异分析：[C430](https://openreview.net/forum?id=1mU6ADbjk-c)。置信区间重叠不机械等于不显著，显著性也不由运行数自动建立。
- 将实质错误降格为措辞问题：[C327](https://openreview.net/forum?id=vLz0e9S-iF3)承认关键理论等式错误并计划修订/再投，应如实说明影响。
- 用公共公告替代技术答案，或把决定后帖子算为当时回应：C414/C416 的匹配材料仅能说明覆盖不足；[C401](https://openreview.net/forum?id=ULnHxczCBaE)原评审说 rebuttal 有帮助，但匹配作者帖在决定后，不能重建当时交互。
- 要求改分：[C242](https://openreview.net/forum?id=Zuc_MHtUma4)中的技术解释可分析，改分请求不应仿效。最终决定不使这种措辞成为建议。
- 回避核心质疑、重复摘要、讽刺、指责、夸大贡献、虚构实验/文献、把计划写成完成或在有限空间堆无关内容。

## 检索与逐案引用

从 skill 根目录运行 `python scripts/search_cases.py --help`。默认只输出少量摘要，`--json` 返回所选记录全部字段，包含焦点评审、作者帖与后续 note 链接。

字段解释：

- `observed_response`：归档中观察到的作者回应，不代表独立确认其实验和改稿。
- `followup_status`：已匹配范围的诊断，不是因果或策略成效标签。
- `viewing_depth`、`material_scope_note`、`author_reply_scope`、`all_matched_author_posts_after_decision`：引用时一并考虑。
- `author_location_tokens_unverified`：从作者帖识别的定位词，未核对论文，绝不能直接作为用户论文位置。
- `current_review_rating_not_initial`：当前评分，不用于反推变化。
- `facts_to_confirm_before_reuse`：提醒核对自己的事实，不能复用案例结果。

需要完整核查单个案例时，核对焦点评审、作者回复对象、时间、后续更正和原评审编辑。无法取得完整记录，就保留未知，不假装已读。短小改写并附公开链接，避免大段复制原回复。
