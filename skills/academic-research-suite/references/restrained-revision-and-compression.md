# Restrained Paragraph Revision and Character-Budget Rebuttal Compression

This reference consolidates strict discipline for two high-precision editing tasks: (1) synchronizing Chinese and English LaTeX manuscript paragraphs without semantic drift, and (2) compressing peer-review rebuttals to tight character budgets without dropping statistical qualifiers or overstating completion status.

---

## Part 1: Restrained Academic Revision (Bilingual Paragraph & LaTeX Sync)

Apply these rules whenever revising individual paragraphs, translating edited Chinese drafts into English LaTeX, or polishing technical sections inside a paper workbench:

1. **Replace vague praise with concrete mechanisms**:
   - Eliminate unsupported evaluative adjectives (`simple and effective`, `novel`, `state-of-the-art`, `dramatically`, `seamless`).
   - State the exact operational mechanism, information constraint, and quantitative boundary instead.
2. **Enforce strict evidence bounds**:
   - Never introduce numbers, p-values, datasets, citations, or ablations absent from the author's verified source text or experimental records.
   - Preserve exact scope qualifiers verbatim (e.g., `single-subject`, `zero extra parameters`, `frozen backbone`, `offline target-conditioned calibration`).
3. **Preserve bilingual proposition fidelity**:
   - Treat the author-approved source paragraph as the semantic source of truth.
   - Maintain one-to-one logical relations, negation, comparison direction, statistical caveats, and numerical bounds between Chinese and English; never soften a limitation or strengthen a claim during translation.
4. **Maintain LaTeX structural hygiene**:
   - Preserve all existing `\cite{}` / `\citep{}` keys, `\ref{}` / `\eqref{}` labels, macros, custom math notation, and environments consistently with the surrounding manuscript.
   - Never silently alter variable names, table numbers, or section references.
5. **Paragraph cadence**:
   - Lead with the core scientific point or empirical contrast, follow with mechanism and direct evidence, and close with the bounded implication.

---

## Part 2: Rebuttal Precision Discipline (Strict Character-Budget Compression)

Apply these rules whenever drafting, consolidating, or compressing reviewer rebuttals under hard character limits (e.g., OpenReview / AAAI / NeurIPS / ICML / ICLR rebuttal forms):

1. **Allocate budget to substantive weaknesses first**:
   - Prioritize core methodological critiques, empirical gaps, and decision-relevant clarification questions.
   - Merge overlapping points while retaining explicit mapping to reviewer IDs (`R1.W1 / R1.Q2`); eliminate hollow flattery, repeated background, and generic self-praise.
2. **Maintain an ironclad factual boundary on revision status**:
   - Never convert a planned or in-progress revision into an already-completed claim (`We have added`, `We now show`, `We revised Section X`) unless explicitly backed by completed results or verified updated manuscript text.
   - Separate completed revisions (with exact section/table/line pointers) from planned camera-ready or future additions explicitly.
3. **Preserve scientific qualifiers under compression**:
   - Count characters strictly according to the venue form rules (typically Unicode characters including spaces, punctuation, and line breaks; verify on the live portal when unspecified).
   - When trimming text to fit the budget, cut filler phrases, redundant transitions, and repeated setup — **never delete statistical uncertainty bounds (95% CI, p-values, sample counts), negative/mixed findings, or scope boundaries** whose omission would inflate the claim.
4. **Cross-verify manuscript pointers**:
   - Whenever a rebuttal item references a revised section, equation, table, or figure, verify that the claim matches the finalized LaTeX wording and numbering verbatim.
5. **Maintain sentence-aligned bilingual auditability**:
   - Keep the Chinese author-audit version aligned point-by-point with the English submission draft so the human author can verify every factual boundary and commitment before submission.
