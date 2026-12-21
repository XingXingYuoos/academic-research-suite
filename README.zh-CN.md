# Academic Research Suite（全链路顶会科研统一大 Skill）

<p align="center"><strong>完全自包含的一体化 Agent Skill：集成 Gate 0 辩证立题、预注册证伪实验、顶会写作品味、ACL Main 综述 7-Gate 门禁、内置 284 张离线参考图检索画廊、出版级 Matplotlib 与 booktabs 三线表套件，以及 500 例 ICLR Reviewer/AC 双视角审稿回复模拟。</strong></p>

<p align="center">
  <a href="https://github.com/XingXingYuoos/academic-research-suite/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/XingXingYuoos/academic-research-suite/actions/workflows/tests.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-006450.svg"></a>
  <img alt="Self-Contained Skill" src="https://img.shields.io/badge/Agent--Skill-Self--Contained-0D7DBA.svg">
  <img alt="284 Offline Previews" src="https://img.shields.io/badge/Figure--Gallery-284%20Offline%20Previews-5A3E85.svg">
  <img alt="500 ICLR Cases" src="https://img.shields.io/badge/Rebuttal--DB-500%20ICLR%20Cases-B5542D.svg">
  <img alt="English and Chinese" src="https://img.shields.io/badge/docs-English%20%7C%20中文-404040.svg">
</p>

[English](README.md) · 简体中文

**Academic Research Suite** 将学术论文从立题价值审查、实验设计、参考图检索筛选、出版级绘图制表、系统综述门禁、盲审收敛到有证据边界的审稿回复整合为**单一自包含、渐进式按需加载的 Agent Skill**，无需额外部署独立依赖。

## 五大核心模块

| 模块 | 包含能力 | 主要参考文档与可执行工具 |
|---|---|---|
| **1. 立题筛选与实验护栏** | Gate 0 真实需求与反历史残差否决、`Significance` 与 `Soundness` 分离、反防御性窄化生态覆盖审计、`HARD GO / PIVOT / HARD KILL` 预注册矩阵、三类前置对照、训练/推理协议分名、泄漏与 DUA 合规检查 | `scientific-taste-and-anti-goodhart.md`、`dialectical-core.md`、`evidence-and-experiments.md`、`owner-paper-taste.md`、[validate_work_product.py](skills/academic-research-suite/scripts/validate_work_product.py) |
| **2. 顶会写作、双语修订与综述门禁** | 以具体物理与模型行为取代空泛抽象名词、消除中英 AI 模板串、7 篇顶会标杆原句剖析、摘要硬字数红线、零容忍规范术语清单、保持命题与引文一致的双语 LaTeX 修订、ACL Main 实证 7-Gate 综述门禁 | `top-venue-writing-taste.md`、`exemplar-dissection.md`、`section-playbook.md`、`translation-and-language.md`、`restrained-revision-and-compression.md`、`acl-main-survey-rubric.md` |
| **3. 内置科研图检索画廊、绘图制表与学术 UI** | **两阶段绘图流程**：阶段一直接调用**内置纯标准库图库引擎**（覆盖 10 类图型共 284 张离线参考预览图，零外部安装）做检索与偏好选择；阶段二基于低饱和莫兰迪/复古宝石色盘、Times/STIX 衬线字体、精确栏宽、`audit_figure()` 防重叠审计完成出图；内置零竖线 `booktabs` 制表器、`<= 4` 色水平公式架构图规范及 Apple × Linear 学术界面令牌 | `figure-gallery-workflow.md`、`palettes-and-typography.md`、`chart-archetypes.md`、`latex-tables.md`、`schematic-diagrams.md`、`academic-ui-taste.md`、[figure_gallery.py](skills/academic-research-suite/scripts/figure_gallery.py)、[academic_plot_kit.py](skills/academic-research-suite/scripts/academic_plot_kit.py)、[latex_table_builder.py](skills/academic-research-suite/scripts/latex_table_builder.py) |
| **4. 独立盲审、Reviewer/AC 模拟与审稿回复** | 内部收敛式审稿（`FATAL/MAJOR/MINOR/EXPRESSION/EXTERNAL-EVIDENCE`）、四态证据台账、编号对齐表格驱动 Rebuttal、基于评审原文的 Reviewer + AC 双视角判断模拟、可检索 **500 例 ICLR 2022/2023 公开案例库**，以及保留统计边界的严格字符限额压缩 | `review-and-convergence.md`、`rebuttal-playbook.md`、`iclr-rebuttal-workflow.md`、`reviewer-ac-simulation.md`、`case-lessons.md`、`cases.jsonl`、[search_cases.py](skills/academic-research-suite/scripts/search_cases.py) |
| **5. 可选 LaTeX 实时同步桥** | 对接自建 TexLite 服务的实时读写、插图上传、网页批注回复与远程编译工作流（凭据严格外置，不入仓库） | `texlite-bridge.md` |

## 出版级视觉样例（合成演示数据）

以下全部图表均由 [academic_plot_kit.py](skills/academic-research-suite/scripts/academic_plot_kit.py) 与 [latex_table_builder.py](skills/academic-research-suite/scripts/latex_table_builder.py) 程序化生成，并通过 `audit_figure()` 零裁切、零重叠校验。

### 1. 多子图 95% 置信区间灵敏度曲线与节点散点带

<p align="center">
  <img src="assets/demo_multipanel_sensitivity.png" alt="多子图灵敏度曲线与节点散点带" width="96%">
</p>

### 2. 正方形配对 `y = x` 散点图与单栏对数参数量跃升图

<table>
  <tr>
    <td width="58%" align="center">
      <img src="assets/demo_paired_identity_scatter.png" alt="跨队列正方形配对散点图" width="100%"><br/>
      <sub><b>配对 <code>y = x</code> 散点图</b> · 五队列互异颜色形状映射，粗体 <code>(a)/(b)</code> 子图标签</sub>
    </td>
    <td width="42%" align="center">
      <img src="assets/demo_param_performance_jump.png" alt="单栏对数参数量与性能配对跃升图" width="100%"><br/>
      <sub><b>对数参数配对跃升图</b> · 13 色 WCAG &ge; 4.5:1 对比度、斜线填充与阴性对照外圈</sub>
    </td>
  </tr>
</table>

### 3. 发散热力图、100% 水平堆叠占比与对数频谱分位带

<table>
  <tr>
    <td width="48%" align="center">
      <img src="assets/demo_diverging_heatmap.png" alt="蓝白酒红发散热力图及边际均值" width="100%"><br/>
      <sub><b>发散热力图</b> · 蓝—白—酒红零点居中配色及行列边际 <code>Mean</code></sub>
    </td>
    <td width="52%" align="center">
      <img src="assets/demo_stacked_composition.png" alt="带样本量的100%水平堆叠条形图" width="100%"><br/>
      <sub><b>100% 堆叠占比图</b> · 右对齐样本量 <code>n</code> 与极窄区块自动隐藏标注</sub><br/><br/>
      <img src="assets/demo_spectral_quantile_curve.png" alt="对数纵轴频谱中位数与分位阴影带" width="100%"><br/>
      <sub><b>对数频谱分位带</b> · 中位数曲线 + 35–65 分位阴影带 + 频段参考线</sub>
    </td>
  </tr>
</table>

### 4. 脚本自动生成的零竖线 `booktabs` LaTeX 三线表

<p align="center">
  <img src="assets/demo_tables_preview.png" alt="脚本生成的 booktabs 三线表示例" width="92%">
</p>

## 快速安装

直接兼容 **Codex**、**Claude Code**、**Antigravity**、**Orca** 及任意支持 `SKILL.md` 的 Agent，无需另装 `AgentFigureGallery` 或配置环境变量。

**macOS / Linux（一键同步至 `~/.agents`、`~/.claude`、`~/.codex`）**

```bash
git clone https://github.com/XingXingYuoos/academic-research-suite.git
bash ./academic-research-suite/install.sh
```

**Windows PowerShell（一键安装）**

```powershell
git clone https://github.com/XingXingYuoos/academic-research-suite.git
powershell -ExecutionPolicy Bypass -File .\academic-research-suite\install.ps1
```

也可直接将 `skills/academic-research-suite/` 复制到任意 Agent 的 `skills/` 目录中使用。

## 内置可执行工具链

全部核心命令行工具仅依赖 **Python 3.10+ 标准库**（仅使用 `academic_plot_kit.py` 渲染图像时需 `matplotlib` 与 `numpy`）：

```bash
# 1. 一键全量自检（链接、284 张离线预览图、画廊往返、500 例 ICLR 库与脚本）
python skills/academic-research-suite/scripts/verify_suite.py

# 2. 检索参考图并启动内置本地科研图画廊（284 张预览图全部离线内置）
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

## 仓库结构

```text
academic-research-suite/
├── README.md
├── README.zh-CN.md
├── LICENSE
├── THIRD_PARTY_ATTRIBUTION.md
├── install.sh / install.ps1
├── .github/workflows/tests.yml
├── assets/                                  # 7 张合成演示预览图
├── skills/academic-research-suite/          # 可直接复制安装的完全自包含 Skill
│   ├── SKILL.md                             # 渐进式按需路由主文件
│   ├── README.md
│   ├── agents/openai.yaml
│   ├── figure_gallery/                      # 内置 MIT AgentFigureGallery 引擎、前端与 284 张预览图
│   ├── references/                          # 27 份专题规范文档与 500 例 ICLR 案例库（cases.jsonl）
│   ├── scripts/                             # 7 个可执行 Python 工具与自检脚本
│   └── templates/                           # 独立 booktabs LaTeX 表格模板
└── tests/
    └── test_suite.py                        # 结构、链接、图库往返、案例库与脱敏安全测试
```

## 测试校验

```bash
python -m unittest discover -s tests -v
```

## 开源致谢与许可

- 本项目以 [MIT License](LICENSE) 开源发布。
- 内置科研图检索画廊引擎、前端界面与 284 张公开精选预览包基于 MIT 协议的上游项目 [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery)；ICLR 审稿回复案例检索索引基于公开 OpenReview 归档 [qhjqhj00/iclr-openreview-reviews](https://github.com/qhjqhj00/iclr-openreview-reviews)。完整归属声明见 [THIRD_PARTY_ATTRIBUTION.md](THIRD_PARTY_ATTRIBUTION.md)。
