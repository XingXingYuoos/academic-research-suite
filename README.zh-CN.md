<p align="center">
  <img src="assets/plates/hero_banner_zh.png" alt="Academic Research Suite — 自包含渐进式全链路科研统一大 Skill 总控架构" width="100%">
</p>

<p align="center">
  <a href="https://github.com/XingXingYuoos/academic-research-suite/actions/workflows/tests.yml"><img alt="CI Tests" src="https://github.com/XingXingYuoos/academic-research-suite/actions/workflows/tests.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-006450.svg?style=flat"></a>
  <img alt="284 Offline Figure Previews" src="https://img.shields.io/badge/Figure%20Gallery-284%20Offline%20Previews-0D7DBA.svg?style=flat">
  <img alt="500 ICLR Cases" src="https://img.shields.io/badge/ICLR%20Archive-500%20Indexed%20Cases-B5542D.svg?style=flat">
  <img alt="Zero External Skill Install" src="https://img.shields.io/badge/Dependencies-Pure%20Python%20Stdlib-475569.svg?style=flat">
</p>

<p align="center">
  <a href="README.md">English</a> &nbsp;·&nbsp; <strong>简体中文</strong> &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="#快速安装">快速安装</a> &nbsp;·&nbsp;
  <a href="#五大核心模块与流程图解">模块流程图解</a> &nbsp;·&nbsp;
  <a href="#出版级图表样例">视觉样例</a> &nbsp;·&nbsp;
  <a href="#内置命令行工具链">CLI 工具链</a>
</p>

---

**Academic Research Suite** 将顶刊顶会科研全流程——Gate 0 价值筛选、预注册证伪实验、顶会克制写作、ACL Main 综述 7-Gate 审计、内置 284 张离线参考图检索画廊、出版级 Matplotlib 与 `booktabs` 三线表套件，以及 500 例 ICLR Reviewer/AC 双视角审稿回复模拟——整合为**单一自包含、渐进式按需加载的 Agent Skill**。

## 快速安装

开箱即用支持 **Codex CLI**、**Claude Code**、**Antigravity**、**Orca** 与 **Paper Workbench**，无需另装外部 `AgentFigureGallery` 或配置环境变量。

<table>
<tr>
<td width="50%" valign="top">

**macOS / Linux（一键安装）**

```bash
git clone https://github.com/XingXingYuoos/academic-research-suite.git
bash ./academic-research-suite/install.sh
```

</td>
<td width="50%" valign="top">

**Windows PowerShell（一键安装）**

```powershell
git clone https://github.com/XingXingYuoos/academic-research-suite.git
powershell -ExecutionPolicy Bypass -File .\academic-research-suite\install.ps1
```

</td>
</tr>
</table>

> 也可直接将 `skills/academic-research-suite/` 放入任意 Agent 的 `skills/` 目录，在对话中输入 **`$academic-research-suite`**（或直接下达具体科研任务）触发。

---

## 五大核心模块与流程图解

各模块由 `SKILL.md` 总控按路由按需加载，避免无关规范占用上下文，并确保立题、实验、写作、制图与审稿回复保持同一口径。

### 模块 01 · 立题筛选与预注册证伪实验护栏

<p align="center">
  <img src="assets/plates/module_01_framing_zh.png" alt="模块 01 示意图与工作流：Gate 0 价值否决、三层辩证内核、预注册裁决矩阵、三类前置对照与反防御性窄化" width="100%">
</p>

- **Gate 0 价值否决**：先核验真实临床/系统痛点与社区核心问题，再决定是否推进方法与修辞；若仅为极薄历史残差，立即中止复杂度堆叠并给出 `PIVOT / KILL` 重锚定选项。
- **预注册证伪矩阵**：算力放量前锁定 `HARD GO / PIVOT / HARD KILL` 阈值、低成本快速证伪探针，并在初稿阶段内置三类前置对照（混杂剥离、结构性阴性对照 $\Delta \approx 0$、洁净选择性检验）。
- **反防御性窄化与协议边界**：每次筛选过滤必须透明汇报保留样本占比 `%`，独立评判 `Significance` 与 `Soundness`，强制区分训练期与推理期协议命名（`Method-Env` 与 `Method-Cal`），严禁受控 DUA 隐私数据进入非 ZDR 外部 API。

---

### 模块 02 · 顶会写作规范、双语 LaTeX 修订与 ACL Main 7-Gate 综述审计

<p align="center">
  <img src="assets/plates/module_02_writing_zh.png" alt="模块 02 示意图与工作流：双轨写作规范、具体物理机制叙事、双语 LaTeX 零漂移同步与 ACL Main 7-Gate 综述门禁" width="100%">
</p>

- **具体物理机制取代抽象名词**：对标 7 篇真实顶刊顶会标杆原文（He 2016、Zhang 2017、Recht 2019、McCoy 2019、Ilyas 2019、Geirhos 2019/2020、DeGrave 2021），清除中英 AI 模板起手串、夸饰形容词与摘要中的防御性工程补丁。
- **零漂移双语 LaTeX 修订**：同步中英文段落时逐句锁定否定关系、统计边界、范围限定词及全部 `\cite{}` / `\ref{}` 引文符号。
- **ACL Main 实证 7-Gate 综述门禁（`survey`）**：逐项核验计算语言学主语（`G1`）、正交坐标系与图文表一致性（`G2`）、对称批判中立性（`G3`）、社区可操作评估工具（`G4`）、8 页分层与定量锚点（`G5`）、三层结论收束（`G6`）及零禁用词与零硬伤终检（`G7`）。

---

### 模块 03 · 内置科研图检索画廊、Matplotlib 套件、三线表与架构图

<p align="center">
  <img src="assets/plates/module_03_visuals_zh.png" alt="模块 03 示意图与工作流：阶段一内置 284 张离线参考图检索筛选，阶段二莫兰迪衬线 Matplotlib 渲染、audit_figure 自动碰撞审计与零竖线 booktabs 制表" width="100%">
</p>

- **阶段 1 · 内置参考图画廊（`scripts/figure_gallery.py`）**：纯 Python 标准库检索引擎、本地网页画廊界面与 **284 张离线精选预览图**（覆盖 10 类图型）全部内置，零外部安装直接执行 `query → gallery --serve → prefer → bundle` 导出选中参考包。
- **阶段 2 · 出版级规范转译与审计（`scripts/academic_plot_kit.py`）**：保留参考版式结构，强制落地低饱和莫兰迪/复古宝石色盘（`WCAG >= 4.5:1`）、Times/STIX 衬线体、精确印刷栏宽（`3.3125 in` / `7.00–7.16 in`）、顶部居中无框共享图例及 `audit_figure()` 防重叠审计，输出矢量 `PDF`（Type 42 字体嵌入）+ `600 DPI PNG`。
- **程序化三线表与架构图护栏**：由 [latex_table_builder.py](skills/academic-research-suite/scripts/latex_table_builder.py) 从 JSON/CSV 结果文件直出零竖线 `booktabs` 表格（杜绝手工抄数）；方法架构图严格控制在 `<= 4` 种语义色、纯水平数学公式与显式分支框。

---

### 模块 04 · 独立盲审收敛、Reviewer/AC 双视角模拟与 500 例 Rebuttal

<p align="center">
  <img src="assets/plates/module_04_rebuttal_zh.png" alt="模块 04 示意图与工作流：内部收敛式独立盲审与外部 500 例 ICLR 证据边界 Rebuttal 及双视角模拟" width="100%">
</p>

- **内部收敛盲审（`review`）**：脱离历史惯性独立核查最新版稿件，分离 `Significance` 与 `Soundness`，按 `FATAL / MAJOR / MINOR / EXPR / EXT` 五级定级，连续两轮无重大缺陷即收敛并防批判膨胀。
- **500 例 ICLR 案例库与双视角模拟（`rebuttal`）**：先核对目标届次官方字数/字符数与 AI 披露政策，再调用 [search_cases.py](skills/academic-research-suite/scripts/search_cases.py) 检索 500 例 ICLR 2022/2023 公开案例，并基于评审原文执行 Reviewer 与 AC 双视角判断变化模拟（不虚构隐藏动机、不承诺改分）。
- **四态证据台账与限额压缩**：严格区分“材料已证实 / 待作者确认 / 目前无证据 / 未来计划未完成”，起草 `W1/Q1` 编号对齐、表格驱动的回复并在字符限额压缩时完整保留统计置信区间与结论边界。

---

### 模块 05 · 自包含全平台分发与可选 TexLite 实时同步桥

<p align="center">
  <img src="assets/plates/module_05_delivery_zh.png" alt="模块 05 示意图与工作流：单包全平台一键安装与可选 TexLite 浏览器实时编辑编译链路" width="100%">
</p>

- **单包全平台分发**：将 `SKILL.md`、27 份专题手册、7 个标准库脚本、284 张离线预览图与 500 例 ICLR 案例封装于同一便携目录，一键安装至 Codex、Claude Code、Antigravity、Orca 与 Paper Workbench 并经 `scripts/verify_suite.py` 自动验真。
- **可选 TexLite 实时同步（`latex-sync`）**：支持原子读写补丁、矢量图上传、Yjs WebSocket 浏览器实时刷新、多核 `latexmk` 编译与网页行内批注回复，服务器凭据严格外置不入仓库。

---

## 出版级图表样例

以下全部统计图与三线表均基于合成演示数据由 [academic_plot_kit.py](skills/academic-research-suite/scripts/academic_plot_kit.py) 与 [latex_table_builder.py](skills/academic-research-suite/scripts/latex_table_builder.py) 程序化生成，并通过 `audit_figure()` 零裁切、零重叠校验。

<p align="center">
  <img src="assets/demo_multipanel_sensitivity.png" alt="多子图 95% 置信区间灵敏度曲线与节点散点带" width="96%">
</p>

<table>
  <tr>
    <td width="57%" align="center">
      <img src="assets/demo_paired_identity_scatter.png" alt="跨队列正方形配对散点图" width="100%"><br/>
      <sub><b>配对 <code>y = x</code> 散点图</b> · 五队列互异颜色形状映射，粗体 <code>(a)/(b)</code> 子图标签</sub>
    </td>
    <td width="43%" align="center">
      <img src="assets/demo_param_performance_jump.png" alt="单栏对数参数量与性能配对跃升图" width="100%"><br/>
      <sub><b>对数参数配对跃升图</b> · 13 色 WCAG &ge; 4.5:1 对比度、斜线填充与阴性对照外圈</sub>
    </td>
  </tr>
  <tr>
    <td width="57%" align="center">
      <img src="assets/demo_diverging_heatmap.png" alt="蓝白酒红发散热力图及边际均值" width="100%"><br/>
      <sub><b>发散热力图</b> · 蓝—白—酒红零点居中配色及行列边际 <code>Mean</code></sub>
    </td>
    <td width="43%" align="center">
      <img src="assets/demo_stacked_composition.png" alt="带样本量的 100% 水平堆叠条形图" width="100%"><br/>
      <sub><b>100% 堆叠占比图</b> · 右对齐样本量 <code>n</code> 与极窄区块自动隐藏标注</sub><br/><br/>
      <img src="assets/demo_spectral_quantile_curve.png" alt="对数纵轴频谱中位数与分位阴影带" width="100%"><br/>
      <sub><b>对数频谱分位带</b> · 中位数曲线 + 35–65 分位阴影带</sub>
    </td>
  </tr>
</table>

<p align="center">
  <img src="assets/demo_tables_preview.png" alt="脚本自动生成的零竖线 booktabs LaTeX 三线表示例" width="92%">
</p>

---

## 内置命令行工具链

全部核心命令行工具仅依赖 **Python 3.10+ 标准库**（仅使用 `academic_plot_kit.py` 渲染图像时需 `matplotlib` 与 `numpy`）：

```bash
# 1. 一键全量自检（链接、284 张离线预览图、画廊往返、500 例 ICLR 案例库与脚本）
python skills/academic-research-suite/scripts/verify_suite.py

# 2. 检索参考图并启动内置科研图画廊（284 张预览图全部离线内置）
python skills/academic-research-suite/scripts/figure_gallery.py query --task "multi-panel cross-cohort benchmark"
python skills/academic-research-suite/scripts/figure_gallery.py gallery --plot-type benchmark_performance --limit 30 --serve
python skills/academic-research-suite/scripts/figure_gallery.py prefer --session <session_id> --like B01 --select B01
python skills/academic-research-suite/scripts/figure_gallery.py bundle --session <session_id> --copy-scripts

# 3. 检索内置 500 例 ICLR 2022/2023 审稿回复案例库（只读）
python skills/academic-research-suite/scripts/search_cases.py 公平 --limit 4
python skills/academic-research-suite/scripts/search_cases.py --case C077 --json

# 4. 由 JSON 指标文件自动生成零竖线 booktabs LaTeX 表格
python skills/academic-research-suite/scripts/latex_table_builder.py --input metrics.json --kind plug_and_play --mode ci_dagger --output table.tex

# 5. 校验长篇研究、实验或审稿回复工作产物包
python skills/academic-research-suite/scripts/validate_work_product.py research_writing_output --route full --min-review-rounds 2 --strict-v2
```

> 如需后续挂载外部下载的 16k+ `full-public` 大图库，运行 `figure_gallery.py` 时附加 `--kb-root <目录>`（或设置环境变量 `ACADEMIC_SUITE_FIGURE_KB_ROOT`）即可，不影响内置整体。

<details>
<summary><strong>展开完整 15 条按需路由对照表与仓库目录结构</strong></summary>

### 按需路由矩阵（`SKILL.md`）

| 路由 | 适用场景 | 核心参考文档与工具 |
|---|---|---|
| `diagnose` / `idea-fusion` | Gate 0 价值筛查、选题诊断、思路融合 | `scientific-taste-and-anti-goodhart.md`、`dialectical-core.md`、`owner-paper-taste.md` |
| `method-design` / `experiment-design` | 方法架构设计、`HARD GO/PIVOT/KILL` 矩阵、三类前置对照 | `evidence-and-experiments.md`、`artifact-templates.md`、`validate_work_product.py` |
| `section-rewrite` / `bilingual-sync` / `full-paper` | 章节重构、段落双语 LaTeX 同步、全稿精修 | `section-playbook.md`、`top-venue-writing-taste.md`、`exemplar-dissection.md`、`translation-and-language.md`、`restrained-revision-and-compression.md` |
| `survey` | ACL Main / 顶会系统综述提纲、撰写与 7-Gate 审计 | `acl-main-survey-rubric.md`、`top-venue-writing-taste.md` |
| `figure` / `schematic` / `table` / `academic-ui` | 两阶段科研出图、架构图、`booktabs` 三线表、学术 UI | `figure-gallery-workflow.md`、`palettes-and-typography.md`、`chart-archetypes.md`、`latex-tables.md`、`schematic-diagrams.md`、`academic-ui-taste.md`、`figure_gallery.py`、`academic_plot_kit.py`、`latex_table_builder.py` |
| `review` / `rebuttal` | 收敛盲审、Reviewer/AC 模拟、500 例检索、字符限额压缩 | `review-and-convergence.md`、`rebuttal-playbook.md`、`iclr-rebuttal-workflow.md`、`reviewer-ac-simulation.md`、`case-lessons.md`、`cases.jsonl`、`search_cases.py` |
| `latex-sync` | 可选 TexLite 实时同步、传图与远程编译 | `texlite-bridge.md` |

### 仓库目录结构

```text
academic-research-suite/
├── README.md / README.zh-CN.md
├── LICENSE / THIRD_PARTY_ATTRIBUTION.md
├── install.sh / install.ps1
├── .github/workflows/tests.yml
├── assets/
│   ├── plates/                              # 12 张中英文 2x Retina 架构与模块流程图
│   └── demo_*.png                           # 7 张合成演示出版级图表样例
├── skills/academic-research-suite/          # 可直接复制安装的完全自包含 Skill
│   ├── SKILL.md                             # 渐进式按需路由主文件
│   ├── agents/openai.yaml
│   ├── figure_gallery/                      # 内置 MIT AgentFigureGallery 引擎、前端与 284 张预览图
│   ├── references/                          # 27 份专题规范文档与 500 例 ICLR 案例库（cases.jsonl）
│   ├── scripts/                             # 7 个可执行 Python 工具与 verify_suite.py
│   └── templates/                           # 独立 booktabs LaTeX 表格模板
└── tests/
    └── test_suite.py                        # 结构、链接、双语对齐、图库、案例库与脱敏安全测试
```

</details>

---

## 测试校验、开源致谢与许可

运行跨平台结构校验与脱敏安全门禁测试：

```bash
python -m unittest discover -s tests -v
```

- 本项目基于 [MIT License](LICENSE) 开源发布。
- 内置科研图检索画廊引擎、前端与 284 张精选公开预览图基于 MIT 协议的上游项目 [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery)；ICLR 审稿回复案例索引基于公开 OpenReview 归档 [qhjqhj00/iclr-openreview-reviews](https://github.com/qhjqhj00/iclr-openreview-reviews)。完整归属声明见 [THIRD_PARTY_ATTRIBUTION.md](THIRD_PARTY_ATTRIBUTION.md)。
