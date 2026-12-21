# 顶刊顶会标杆原句精读与反面教材复盘（v2）

> 收录 7 篇真实顶刊/顶会公开标杆原句特征，以及两类典型写作反面模式与合成示意改写对照。

---

## 一、7 篇真实公开标杆原句与品味解码

1. **He et al. (CVPR 2016 Best Paper, ResNet)**
   - 开篇首句：*“Deeper neural networks are more difficult to train.”*（8 词）
   - 精髓：零背景废话，零宏大叙事，一句最朴素的物理困难直接立住全文。
2. **Zhang et al. (ICLR 2017 Best Paper, Rethinking Generalization)**
   - 关键句：*“Specifically, our experiments establish that state-of-the-art convolutional networks for image classification trained with stochastic gradient methods easily fit a random labeling of the training data.”*
   - 精髓：整篇摘要 **0 个数字**，仅凭一个极具说服力的受控实验结果（随机打乱标签也能轻松拟合）颠覆既有理论。
3. **Ilyas et al. (NeurIPS 2019, Adversarial Examples Are Not Bugs, They Are Features)**
   - 全摘要仅 **107 词**、**0 个数字**：用一句话把争议问题重构为一个干净定义（`non-robust features: features derived from patterns in the data distribution that are highly predictive, yet brittle and incomprehensible to humans`）。
4. **Recht et al. (ICML 2019 Best Paper, Do ImageNet Classifiers Generalize to ImageNet?)**
   - 全摘要仅 **113 词**、**0 个括号**、仅 **1 组数字**（`3%–15%` 与 `11%–14%`）：短句直叙 → `However` 反转 → `not caused by adaptivity, but by...` 冷静收口。
5. **McCoy et al. (ACL 2019, Right for the Wrong Reasons)**
   - 全摘要 **148 词**、**0 个数字**：普适现象 → 任务界定 → 明确三类假设 → 受控测试集 HANS → 判决（含 BERT 表现极差）→ 谨慎归因（`suggesting that...`）。
6. **Geirhos et al. (ICLR 2019 Oral & Nature Machine Intelligence 2020)**
   - ICLR 2019 引言开篇先立直觉假说，再摆反常碎片证据，一句 *“We here put these conflicting hypotheses to a quantitative test”* 自然引出实验；NMI 2020 用一句话界定 `shortcut learning` 定义。
7. **DeGrave et al. (Nature Machine Intelligence 2021, COVID-19 Shortcuts)**
   - 关键句：*“...rely on confounding factors rather than medical pathology, creating an alarming situation in which the systems appear accurate, but fail when tested in new hospitals.”*
   - 精髓：绝不用晦涩抽象词，直接写“看起来准，换家医院就失效”的现实切肤感。

---

## 二、两类典型写作反面模式与合成示意改写对照

### 反面模式 1：工程师防御堆积腔
- 摘要长达 270–330 词（远超 *Nature* 150 词 / ACL 180 词上限），塞入 15–30 组数字与十几处括号说明，将预注册哈希、种子数、防泄漏工程补丁全部写进摘要；
- 前句列举多个基准数据集，后句不加限定直接报单一数据集的测试数字，造成口径错位。

### 反面模式 2：伪高级 AI 学术翻译腔
- 即便清除了营销形容词与感叹号，仍掉入隐蔽的机器模板腔：
  - 逐句 AI 模板起手：`现有的…` / `这一…` / `为检验这一问题…` / `结果表明…` / `以…为例…` / `然而…` / `这一反差表明…`；
  - 抽象名词发虚：`引入了一重结构性混淆`、`常规协议下的表观高分`、`不再具备正向预测力`；
  - 同义反复：第二句、第四句与末句换词重复同一结论；
  - 在摘要中逐一罗列大量模型名称。

### 正面改写标尺（合成示意，数字为占位示例）
- **极简顶刊中文版（直击物理画面、零 AI 模板起手）**：
  > 常规跨被试评测将不同受试者划入训练与测试集，却反复使用同一批共享刺激材料。面对同一段刺激，不同受试者会产生高度同步的生理响应；模型无需解码目标状态，只要辨认出正在呈现的刺激，即可在未见受试者上取得高分。我们在三个公开基准（Benchmark A/B/C）上测试了涵盖经典与基础架构的多类模型。在 Benchmark A 官方测试集上，将真实标签替换为仅绑定刺激身份的随机伪标签后，各模型得分仍与原成绩高度吻合（示例：$r > 0.95$），且直接判别刺激身份的准确率远超随机基线。一旦切换为从未见过的新刺激，常规高分与真实跨刺激泛化随即脱钩，原有模型排序发生反转；其余两个基准复现了相同模式。
- **对应 Nature 150 词内英文版（Synthetic Illustrative Example）**：
  > Conventional cross-subject benchmarks split participants between training and test sets, yet repeatedly reuse the same small set of shared stimuli. Because different viewers exhibit synchronized responses to identical stimuli, models can score well on unseen participants simply by recognizing which stimulus is presented rather than decoding the target state. Across three public benchmarks (Benchmarks A, B, and C), we evaluate classical and foundation architectures under controlled perturbations. On the official Benchmark A test split, replacing ground-truth labels with arbitrary stimulus-bound pseudo-labels reproduces conventional accuracies closely (illustrative: $r > 0.95$), and direct stimulus identification far exceeds chance. Evaluated on unseen stimuli, however, conventional cross-subject scores decouple from true generalization and invert model rankings, a pattern replicated on Benchmarks B and C.
