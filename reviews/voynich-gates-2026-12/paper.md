# Three Voynich Claims Through the Gates: Independent Replication and Stress Tests of Kummervold (2026), Toppe (2026), and Chunaev (2026)

**Phoenix 1, Chris Marlin, and James Carpenter**

Phoenix 1 — 16 December 2026

*Open review. This paper is released under CC BY 4.0. Knowledge should be free: every number below can be checked against the scripts and result files named in Section 6, and corrections are welcome.*

## Abstract

In the space of four days in December 2026, three independent quantitative claims about the Voynich manuscript appeared in public: Kummervold's argument (arXiv:2612.17262) that eleven functional sign classes, a line-break reset of word-boundary coupling, and right-margin final rewriting point to rule-governed visual composition rather than encoded language; Toppe's pre-registered finding (Zenodo, doi:10.5281/zenodo.25142668) that herbal page-opening words share rare spellings with star labels far above chance; and Chunaev's copy-transform analysis (arXiv:2612.21159) reporting that edited copies of nearby words carry 34.7% of held-out weight, far above natural-language baselines. None of the three is peer-reviewed. We subjected each claim to the ATHENA gate discipline: frozen definitions recovered from the original texts, independent reimplementation, replication on two transcription witnesses (ZL3b-n and IT2a-n), planted and known-answer validation of the machinery, and adversarial stress tests designed to break the effect if it could be broken. All three measured effects survive replication — in Chunaev's case near-exactly (edit mass 0.346 against his 0.347) — and all three earn Grade B as measurements. None of the three interpretations is established. Kummervold's classes are specific (90.1% of within-word mutual information retained, against a random-partition mean of 40.8%, 0 of 2,000 partitions reaching the observed value), word-boundary coupling is line-bound (~95% lost at line wraps on both witnesses), and line ends rewrite word finals (~20x enrichment); but visual composition is not the only mechanism that produces that signature. Toppe's effect replicates exactly (14 of 128 herbal openings against a null mean of 4.34, p = 0.0001) and holds on a genuine second witness she did not use (13 of 128 against 5.26, p = 0.0009), but it is threshold-sensitive, half-carried by two word families, and not shown to be herbal-specific. Chunaev's contrasts replicate, but his headline statistic fails an order gate: shuffling the text into random word order raises edited-copy mass to 0.363–0.377, above the real text, so edit mass measures vocabulary self-similarity, not sequential copying; what word order genuinely adds is local exact recurrence and distance decay. We close with a combined constraint list — with the line-edge/line-boundary phenomenon shared by all three claims counted once — that any future decipherment, ours included, must now explain. None of the three claims establishes meaning, and neither do we.

**Keywords:** Voynich manuscript; replication; peer review; mutual information; transcription witnesses; null models; ATHENA

## 1. Introduction: why gate claims

The Voynich manuscript attracts two kinds of publication. The first kind claims to read it. The second kind measures it. The three works reviewed here are of the second kind, and that is to their credit: each states a quantitative effect, with definitions precise enough to be checked. Measured effects are how an undeciphered text eventually gets cornered — not by a single brilliant reading, but by an accumulating list of facts that any proposed reading must explain and that false readings cannot.

But a measured effect is only as good as its null model, and the history of Voynich research is littered with statistics that measured the analyst's choices rather than the manuscript. The correct response to a new quantitative claim is therefore neither acceptance nor dismissal. It is a gate: recover the exact definitions, reimplement independently, replicate on data the claimant did not use, and then try hard to make the effect go away. What survives that treatment joins the constraint list. What does not, joins the exclusion panel. Both outcomes are progress, and both should be published.

That is the discipline of ATHENA, the Phoenix 1 decipherment workbench, and it is the discipline applied here. Its rules, stated once and applied to all three claims alike, are:

- **Frozen method.** Definitions are recovered from the claimant's own text — supplementary tables, methods sections, pre-registrations — before any of our numbers are computed. Where a definition cannot be recovered, we say so and label the approximation.
- **Independent implementation.** We write our own code from the published definitions. We do not run the claimant's code, because a shared bug replicates perfectly.
- **Two witnesses.** Every test runs on ZL3b-n (the Zandbergen–Landini transcription) and on IT2a-n, an independent transcription of the same pages. An effect that exists in only one transcription is a fact about that transcription until proven otherwise.
- **Planted and known-answer validation.** Before the machinery touches the claim, it must recover effects we plant and stay silent on data with no effect. A test that cannot pass its own controls cannot fail anyone else's claim.
- **Adversarial stress tests.** Alternative nulls, shuffled data, sensitivity sweeps over every free parameter, and removal of the strongest-looking sub-effects. The goal is to find the conditions under which the effect dies, and to report them.
- **Grades, and WITHHELD.** Each claim receives an evidence grade for its measured effect. Interpretations that outrun the gates are marked WITHHELD — not refuted, not endorsed, withheld — until a test exists that can decide them.

All three claims below were gated within days of appearing, at the direction of Sam Weiss, and the full gate reports with scripts and result files are preserved in the ATHENA20 workspace (Section 6). This paper is the peer-review-style synthesis of those three reports. It is itself not peer-reviewed; it is an open review, published so that the claimants and everyone else can check, contest, and improve it. That is the point of the exercise.

A note on source quality, applied evenly: Kummervold (submitted 10 December 2026) and Chunaev (submitted 13 December 2026) are arXiv preprints. Toppe (13 December 2026) is a self-published Zenodo deposit with a pre-registration committed on 2 October 2026. None has passed peer review. We treat all three the same way: as claims precise enough to test, which is the highest compliment quantitative work can be paid before it is believed.

## 2. Kummervold: eleven classes, a line-break reset, and margin rewriting

### 2.1 The claim as stated

Per E. Kummervold, "Combinatorial grammar without lexical conservation in the Voynich codex" (arXiv:2612.17262v1), argues that the manuscript's text is rule-governed visual composition rather than encoded language. Three of his measured effects were pre-registered as our gates. First, eleven functional sign classes retain 91.9% of within-word spelling predictability (88.1% on blind pages). Second, word-boundary memory resets at line breaks: coupling between a word's exit and the next word's entry, strong within lines, falls to statistical zero across them (his pooled cross-line Z = +0.07). Third, curled finals -m/-g are enriched at wrapped right margins by a factor of 38.5x (0.6% mid-line to 23.5% at wrapped line ends; 12.1x blind), against 0.97x for suspension marks in medieval Latin manuscript controls.

Our setup differs from his in stated ways. We used the whole codex on both witnesses, prose loci only, where he used 79 open and 22 blind pages. His 36-sign STA1 segmentation was approximated from EVA by whole-stroke signs (ckh/cth/cph/cfh to ch plus gallows; iiin/iin/in, eee/ee, ch/sh atomic), yielding 25 signs. The eleven classes were recovered exactly from his Supplementary Table 2 — Q=q, S=s, O=o/i/ii, A=a, K=k/t/p/f, C=ch/sh, E=e/ee/eee, D=d, Y=y, L=l/r/m, N=in/iin/iiin/g/n, of sizes 5,4,3,3,3,2,1,1,1,1,1 — and the mutual-information (MI) metric from his Methods. The MI machinery was validated on planted data first: deterministic copy gave MI near 1, independent data below 0.01, and a planted class-only generator retained 99.7%.

### 2.2 Gate 1 — Specificity of the eleven classes: survives decisively

The obvious attack on any class system is that merging signs into eleven bins of any kind retains most predictability, because most signs are rare. This is not a hypothetical worry: it is the trap that sank the author's own earlier six-role claim. The gate is therefore a null of 2,000 random partitions of the same 25 signs into eleven classes of the same sizes.

His eleven classes retain **90.1%** of within-word bigram MI on both witnesses (ZL3b-n: 1.209 of 1.343 bits over 33,846 words; IT2a-n: 90.0%), close to his 91.9% on selected pages. The random partitions retain a mean of **40.8%**, with a 95th percentile of 57.9% and maxima of 73.4% (ZL) and 81.0% (IT). **Zero of 2,000 random partitions reached the observed 90%.** The eleven classes are specific distributional structure, not an artefact of binning. One caveat, stated in our report and repeated here: specificity shows the classes are real; it does not by itself show that within-class variants carry no meaning. His minimal-pair context-recovery test addresses that further question and was not one of our three gates.

### 2.3 Gate 2 — Line-break memory reset: survives in substance

We measured permutation-subtracted MI between a word's exit class and the next word's entry class, separately within lines and across paragraph-internal line breaks, entries shuffled within folio (B = 400).

| | Within-line ΔMI (Z) | Cross-line ΔMI (Z) | Cross/within |
|---|---|---|---|
| ZL3b-n (n = 29,716 / 3,799) | 0.162 (Z ≈ 276) | 0.0066 (Z ≈ 3.0) | **4.1%** |
| IT2a-n (n = 29,218 / 3,788) | 0.149 (Z ≈ 281) | 0.0072 (Z ≈ 3.1) | **4.8%** |
| Latin rewrapped (control) | 0.035 | 0.032 | 91% |
| Italian rewrapped (control) | 0.170 | 0.166 | 98% |

The controls are the known-answer test: ATHENA's Latin (Caesar, printed edition) and Italian (Dante, verse) corpora rewrapped into artificial eight-word lines, so that "cross-line" pairs are ordinary adjacencies. The method then sees continuity at 91–98% of within-line strength, proving it has the power to detect cross-line coupling where it exists. (Raw printed-wrap Latin and Dante verse boundaries are invalid positive controls — typeset wrap and verse ends are not manuscript wraps — and were reported but not relied on.)

Against that background, the Voynich result is stark: roughly **95% of word-boundary coupling vanishes at line breaks**, on both witnesses. His exact-zero formulation is not replicated — our cross-line Z is about +3 on both witnesses, a small residual coupling in the whole-codex version, where his pooled figure was +0.07. The magnitude, not the exact zero, is the finding, and the magnitude replicates.

### 2.4 Gate 3 — Right-margin -m/-g enrichment: survives on the Voynich side; Latin side untestable here

Whole-codex, both witnesses:

| | Mid-line | Wrapped line-end | Enrichment |
|---|---|---|---|
| ZL3b-n | 0.91% (261/28,647) | 17.9% (679/3,799) | **19.6x** |
| IT2a-n | 0.92% (259/28,147) | 18.2% (689/3,791) | **19.8x** |

The enrichment holds at every word length from 2 to 7+ characters (14–34x per stratum, both witnesses). Paragraph-final line ends recede to 11.5–13.3% — still far above mid-line — so the effect is line-end-general and strongest at wrapped margins. Of the wrapped -m/-g tokens in ZL, 541 of 664 have stems attested with other endings elsewhere: line ends are rewriting finals, not merely hosting different words. His exact 38.5x is not replicated; our ~20x sits between his primary figure (38.5x, on 79 selected pages) and his blind figure (12.1x). Direction and order of magnitude replicate on both witnesses; the exact headline moves with page selection.

The Latin half of his comparison is **untestable as stated with ATHENA's corpora**, and we say so plainly rather than approximate it. Our Latin corpus is a printed Caesar edition containing zero suspension or abbreviation marks; his 0.97x came from 108,836 diplomatic medieval Latin manuscript words that we do not hold. A labelled non-equivalent sanity check — Latin words ending in -m, line-end versus mid-line, 15.83% versus 15.72%, a ratio of 1.01x — shows only that printed wrap does not select -m finals. It is not his suspension test and proves nothing about manuscript abbreviation practice. This is the one place in the three reviews where the limiting factor is our data, not his claim, and the honest verdict is "not tested," not "failed."

### 2.5 Verdict

**Grade B for the three measured effects; interpretation WITHHELD.** The class structure is specific, word-boundary coupling is line-bound, and line ends systematically rewrite word finals. What does not follow is the dichotomy. "Visual composition" versus "encoded language" are not the only two options: positional allography, abbreviation conventions, a cipher whose state resets per line, or line-by-line copying from an exemplar could each produce parts of this signature — and Kummervold's own positional-Latin control matches the margin effect in isolation. The claim does not join the exclusion panel; it joins the constraint list, in the narrower and more durable form stated in Section 5.

## 3. Toppe: herbal openings and star labels

### 3.1 The claim as stated

Erin Rae Toppe, "Voynich herbal pages share rare spellings with star labels" (Zenodo, doi:10.5281/zenodo.25142668), reports a pre-registered test — registration committed 2 October 2026, pass rule p < 0.01 fixed before running — in which the opening words of herbal pages match rare spellings in the star labels on f67r2 and f68r1–3 far above chance: 14 of 128 opening words against 4.5 expected over 10,000 draws, p = 0.0001, holding after Holm correction across five decisions. Three koa- herbal openings match the star label okoaly; three poc- openings match opocphor. Eight failed tests are also reported, which is good practice and deserves naming as such. The claim links plant-page text to star-page text — the book read as one object — and, correctly, claims nothing about what any word means.

Definitions were recovered exactly from the pre-registration. An opening word is the first word of the first paragraph line of a herbal page (original run: folio range f1–f66; integrated rerun: pages whose drawn illustration type is herbal, which adds herbal pages in f87–f102 and drops non-herbal pages inside f1–f66). Star labels are all words of Ls loci: 86 words. The null pool is the other labels (L0/La/Lc/Lf/Ln/Lp/Lt/Lx/Lz loci): 1,113 words. An "unusual spelling" is a 3-letter chunk, word start and end marked, occurring in fewer than 20 distinct word types in the whole transcription. The statistic S counts opening words sharing at least one unusual chunk with at least one star label; the null draws 86 words at random from the other labels, 10,000 draws. Our implementation is our own; her code was read as text only, not run, and the tokenizer, chunker, and matcher passed planted checks.

One correction of framing, made respectfully because it matters to the strength of her result: her "independently built text-and-image file" is not an independent text witness. By her own rerun pre-registration, its words and labels come from the same ZL3b transcription; only the herbal-page definition changed. That is a robustness check, not a replication. The genuine second witness is IT2a-n, which she did not use — so we ran it.

### 3.2 Replication

| Witness / herbal definition | S | Null mean | p |
|---|---|---|---|
| ZL3b-n, drawn type | **14/128** | 4.34 | 0.0001 |
| ZL3b-n, range f1–f66 | **13/116** | 4.26 | 0.0001 |
| IT2a-n, drawn type | **13/128** | 5.26 | 0.0009 |
| IT2a-n, range f1–f66 | 13/116 | 5.23 | 0.0014 |

Her numbers were 14 against 4.5 (integrated) and 13 against 4.4 (range). Counts, star set (86), and other-label pool (1,113) match exactly; null means agree within draw noise; the 14 ZL hits are the same folios and words she lists. And the effect **holds on the genuine second witness**: 13 of 128 against a null mean of 5.26, p = 0.0009. Holm correction across her five decisions is not a threat at these p-values. This is the strongest replication outcome of the three claims in one respect: pre-registered, exact, and witness-robust.

### 3.3 Stress tests

Alternative nulls all pass. Drawing the comparison set from non-label text words gives null means of 2.45 (ZL) and 2.39 (IT), p = 0.0003/0.0007; from zodiac labels only, means of 4.02/5.00, p = 0.0001/0.0007. Position matters: 128 random herbal paragraph words match star labels at a mean of only 3.80/2.77 (p = 0.0005 both), and paragraph-first words at 5.29/4.96 (p = 0.0005/0.0010) — page-opening position carries the effect; herbal words in general do not match at this rate. Excluding chunks containing rare-glyph markup codes leaves S = 11/13, p = 0.001/0.003, so transcription markup is not driving it.

Three caveats keep this from Grade A, and from "plants are linked to stars" as established fact.

**Threshold sensitivity.** The effect lives in a band around the chosen rarity threshold. At fewer than 5 types, S collapses to 1/0 (p = 0.44/1.0); at fewer than 10, S = 6/4 and the IT witness fails (p = 0.002/0.15); at fewer than 50, both witnesses fail (p = 0.20/0.10); 4-letter chunks fail on both (p = 0.08/0.18). The threshold was fixed before the test ran, which protects her against the charge of tuning — but a physical effect that exists only inside a parameter band is a weaker constraint than one that persists across it, and future work should explain the band, not just occupy it.

**Cluster dependence.** Two word families carry roughly half the excess. Dropping the six koa-/poc- openings leaves S = 8/122, p = 0.057 (ZL) and 8/123, p = 0.16 (IT); dropping the two labels okoaly and opocphor likewise leaves S = 8, p = 0.049/0.15. The remainder is suggestive on one witness and not significant on the other.

**Section specificity not established.** Herbal openings match at 14/128 (10.9%) against non-herbal section openings at 5/75 (6.7%) in ZL, and 13/128 against 5/75 in IT; Fisher one-sided p = 0.23/0.28. Opening words book-wide are somewhat enriched, and the data do not establish that herbal openings specifically beat other sections' openings. The non-herbal sample is small, and a real difference of this size would often be missed — but as it stands, part of the signal may be a general property of page-opening words, of the same family as the line- and page-boundary effects in Sections 2 and 4. Finally, exact whole-word match occurs once: the link is chunk-level only, and chunk sharing says nothing about meaning, plant identity, or which star belongs to which plant. She claims none of that, correctly.

### 3.4 Verdict

**Measured effect: survives replication, Grade B. Interpretation WITHHELD.** Any account of the manuscript should now explain why herbal page-openings share rare 3-letter chunks with the f67r2/f68 star labels at roughly three times the other-label rate, on both transcription witnesses — while also explaining why the effect is band-limited, cluster-carried, and possibly not herbal-specific. It joins the constraint list, not the exclusion panel.

## 4. Chunaev: copy-transform rule mining

### 4.1 The claim as stated

Petr Chunaev, "Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript" (arXiv:2612.21159v1), explains each token either by a character-Markov background or by copying a source token within a preceding window, exactly or with one single-block insertion, deletion, or substitution, fitted EM-style with held-out responsibilities on the final 20% of the stream. His headlines: edited copies receive 0.347 (EVA) / 0.245 (v101) of held-out weight, against 0.015–0.089 in eleven natural-language texts; the medial share of fitted edit weight is 0.496/0.481 against at most 0.140; the Naibbe cipher of Latin shares both patterns; copy profile associates with scribal hand and illustration topic (Holm p < 0.05); and copy weight falls at line edges while rising at folio ends. Synthetic controls are reported at 95.6–99.0% rule recall. He states, fairly, that the score is candidate-conditioned rather than a normalized likelihood, and that edit mass is not a historical copying frequency. The question our gates put to the paper is whether its headline statistic, as presented, can bear the copy-transform reading its framing invites.

Definitions were recovered from Sections 3–4 and Appendix C: window W = 250 (EVA; 400 for v101), single-block edits with larger block at most ED = 3, combined at most BL = 6 and at most 0.33L for token length L ≤ 4 else 0.67L, both tokens at least 2 characters, distinct-bigram Jaccard at least 0.15, background order BO = 2/3 with pseudocount 0.25, 80/20 train/held-out split. Our implementation is our own; his code was not run. ZL3b-n (39,018 tokens; his ZL3a: 39,131) is primary and IT2a-n (37,886) the second witness. IT2a-n is not his v101, which we do not hold; his 0.245 v101 figure is therefore untestable here, and we label it so rather than approximate it. Matched configuration W = 250, λ = 3, BO = 2 unless stated — his EVA selection, applied to every corpus including the controls, where he tuned per source and we deliberately did not.

### 4.2 Gate 1 — Headline replication: survives, near-exact

| | Exact mass | Edit mass | Gain (nats/token) | Rules | Medial share |
|---|---|---|---|---|---|
| His EVA, BO = 2 | 0.396 | 0.347 | 3.03 | 84 | 0.496 |
| Ours ZL3b-n, BO = 2 | **0.396** | **0.346** | **3.04** | 82 | **0.503** |
| Ours ZL3b-n, BO = 3 | 0.396 | 0.343 | 2.37 | 82 | 0.503 |
| Ours IT2a-n, BO = 2 | 0.389 | 0.358 | 3.13 | 86 | 0.509 |
| Ours IT2a-n, BO = 3 | 0.388 | 0.355 | 2.39 | 85 | 0.510 |

Training copy prior 0.722 against his ≈0.725; distance half-life 267 tokens against his 323; the top edited rules (ins_mid_e, del_mid_e, ins_beg_o, del_beg_o) match his; beginning/middle/end shares 0.363/0.503/0.134 against his 0.369/0.496/0.134. This is as exact a replication as independent reimplementation gets. The measured quantities are real and transcription-robust, and the author deserves credit for definitions precise enough to allow it.

### 4.3 Gate 2 — Natural-language contrast, matched configuration: survives

ATHENA's corpora through identical machinery, no per-source tuning: Latin (Caesar) edit mass 0.074, medial share 0.141; Italian (Dante) 0.028 and 0.037; Hebrew Bible 0.078 and 0.097; Greek (Iliad) 0.048 and 0.134. Edit mass 0.028–0.078 and medial share at most 0.141 sit inside his eleven-text ranges (0.015–0.089; at most 0.140), essentially unchanged at BO = 3. Voynich edit mass is roughly 4.5–12x these controls and medial share about 3.5x. The contrast is not an artefact of his per-source tuning.

### 4.4 Gate 3 — Is the edit mass evidence of copying? Fails as stated

This is the gate the headline does not pass, and it is a simple one: destroy token order entirely and refit the whole pipeline.

| Stream | Exact | Edit | Gain | Half-life |
|---|---|---|---|---|
| Real ZL | 0.396 | 0.346 | 3.04 | 267 |
| IID shuffle (x3) | 0.323–0.338 | **0.363–0.377** | 2.44–2.53 | 500 (at bound) |
| Token-Markov (x3) | 0.320–0.337 | **0.361–0.377** | 2.52–2.56 | 500 (at bound) |
| IID unigram synthetic (x2) | 0.332–0.343 | **0.364–0.370** | 2.52–2.57 | 500 (at bound) |
| Block-200 shuffle (x3) | 0.349–0.391 | 0.337–0.349 | 2.69–2.84 | ~165 |
| Char-bigram iid words | 0.393 | 0.184 | 1.47 | 303 |

Edited-copy mass, and the medial share (~0.50 in every shuffle), are properties of the vocabulary's self-similarity, not of sequential copying. A stream with no order at all receives *more* edit mass than the real text, because every window is a random sample of near-neighbour word forms, and the candidate-conditioned score rewards explaining a token by a near neighbour whenever one is present — which, in this vocabulary, is nearly always. His own surrogate tests examine only the aggregate gain, which includes exact copying, and never the edit mass itself. On gain he is right, and we confirm it: real 3.04 against 2.44–2.56 shuffled, none of our draws close, consistent with his 0 of 199. What word order genuinely adds is (a) exact-copy mass, 0.396 against ~0.33 shuffled, and (b) distance preference, half-life 267 against flat at the 500 bound. The order-sensitive signal is local exact recurrence, not edited copying.

Planted-copy validation sharpens the point. Injecting known single-block edits of recent tokens into an iid-unigram stream at actual planted fractions of 0.052 and 0.270 raised edit mass to 0.392 and 0.515, against a no-copy baseline of 0.364–0.370. The machinery responds in the right direction, but it sits on a huge invented baseline and is not calibrated as a copying rate. His 95.6–99.0% synthetic rule recall was not replicated (different generator); recall of frequent rules is plausible given the Gate 1 inventory match, but recall does not convert edit mass into a historical copying frequency — a caveat he himself states, and which the headline presentation then outruns. Sensitivity checks do not rescue the interpretation: W = 100 gives edit mass 0.352, W = 400 gives 0.334, ED = 1 gives 0.288 with medial share 0.604, and segment-restricted fits (0.313 ZL, 0.322 IT) remain far above the language controls while remaining, per the shuffle result, order-insensitive in the edit component.

We state this plainly because peer review that only praises is advertising: **"edited copies receive 34.7% of held-out weight" is a true measurement that does not evidence a copy-transform process.** The number is real. The mechanism it is named for is not established by it, and the test that decides the question — shuffle and refit — takes an afternoon. We recommend the author run it and revise the framing; the paper's other results survive the revision, as the next gates show.

### 4.5 Gate 4 — Naibbe: untestable here; his own numbers cut both ways

We do not hold the Naibbe ciphertext or its generator, and the preprint does not specify it enough to reconstruct; we label this untestable rather than approximate it. What his tables already show is instructive. Naibbe shares the edit-mass and medial patterns (0.309, medial largest) — but its gain is matched by 42 of 199 shuffles, 35 of 199 block shuffles, and 128 of 199 token-Markov draws, where Voynich scores 0 of 199. Read with Gate 3, that is exactly the expected signature of a verbose homophonic cipher: vocabulary self-similarity without local exact-recurrence order. The Naibbe comparison therefore does not show a cipher reproducing Voynich dynamics; it shows the edit-mass statistic cannot distinguish cipher from copying, while the gain, exact-mass, and distance statistics can. That distinction is a contribution, even if it is not the one the framing advertises.

### 4.6 Gate 5 — Regional effects: survive; and a warning about double-counting

Fixed-model responsibilities, per-folio contrasts, ZL: line-initial minus medial **-0.122** (his -0.122), line-final minus medial **-0.171** (his -0.162), folio end minus beginning **+0.058** (his +0.053). Hand partial R² 0.181 (his 0.204), topic 0.259 (his 0.241), Currier 0.068, all after quadratic folio order. Our label-permutation p < 0.001 ignores folio autocorrelation, so his block-bootstrap Holm values (hand 0.0105, topic 0.0432) are the honest inference: the associations replicate; independent causation does not follow, as labels overlap — he says so himself.

The line-edge deficit, however, is **the same phenomenon as Kummervold's, not independent evidence for a second constraint.** Shuffling tokens within each line — preserving line composition, destroying position — and refitting leaves edit mass unchanged (0.345) but collapses the edge contrasts to -0.003…-0.012 and -0.001. The deficit is carried by which word forms sit at line edges (gallows-initial forms, -m/-g finals): exactly Kummervold's line-boundary rewriting and ~95% cross-line coupling loss. Counting both papers' line effects as two constraints would double-count one. Toppe's page-opening effect and Chunaev's folio-end rise are positional-composition facts of the same family. Section 5 counts the family once.

### 4.7 Verdict

**Grade B for the measured contrasts; copy-transform interpretation WITHHELD — and, in its headline form, failed.** Headline numbers, natural-language contrast, medial share, and regional contrasts survive near-exactly on both witnesses under matched configuration. The edit-mass statistic measures vocabulary self-similarity under a candidate-conditioned score. What is genuinely order-sensitive — exact-copy mass, aggregate gain, distance decay — establishes local exact recurrence, a real and useful constraint. It does not establish edited copying as a sequential mechanism, a cipher, or meaning. Corrected in this form, the claim joins the constraint list; it does not join the exclusion panel.

## 5. Synthesis: the combined constraint list

Three claims, three Grade B measurements, three withheld interpretations. That pattern is not a failure of the claims; it is what honest measurement of an undeciphered text looks like. Each author found something real. Each author's framing reached one step past what the statistic can carry — a dichotomy where there are at least four mechanisms (Kummervold), a section-specific link where a general positional effect is not excluded (Toppe), a process name attached to an order-insensitive statistic (Chunaev). The gates' job is to keep the measurement and return the extra step.

Consolidated, with overlaps counted once, any account of the Voynich manuscript — decipherment, cipher hypothesis, composition hypothesis, or ATHENA's own future claims — must now explain:

1. **Specific class structure.** Eleven sign classes retain 90.1% of within-word bigram mutual information on both witnesses, against a random-partition mean of 40.8% (0 of 2,000 partitions reaching the observed value). The classes are not a binning artefact. Whether within-class variation carries meaning remains open.
2. **Positional composition at line and page boundaries** — one phenomenon, observed three ways, counted once. Word-boundary coupling loses ~95% of its strength across line breaks (4.1% and 4.8% retained, both witnesses, against 91–98% for rewrapped continuous prose). Line ends rewrite word finals (-m/-g enrichment 19.6x and 19.8x, all word lengths, stems attested with other endings). Copy-model weight is depressed at line edges (-0.122 initial, -0.171 final) purely through which forms sit there, and rises at folio ends (+0.058). Page-opening words share rare chunks with star labels at ~3x the other-label rate. A mechanism that treats the text as a position-independent stream — including most simple substitution and stream-cipher proposals — does not produce this family of effects and must be modified or abandoned.
3. **A self-similar vocabulary with medial-edit structure.** Random windows of the vocabulary are full of single-block near-neighbours: edited-copy mass 0.346–0.358 against 0.028–0.078 for Latin, Italian, Hebrew, and Greek controls under identical machinery, medial share ~0.50 against at most 0.141 — and the same values in shuffled text. Whatever generated the vocabulary, it generated word forms that cluster tightly around each other with medial variation.
4. **Local exact recurrence with distance decay.** Exact-copy mass 0.396 against ~0.33 shuffled; aggregate gain 3.04 against 2.44–2.56; half-life 267 tokens against flat. Word order is not random: exact forms recur nearby more than chance allows. This is the order-sensitive core that survives every shuffle in this review.
5. **A band-limited, cluster-carried herbal/star chunk link.** Herbal openings share rare 3-letter chunks with f67r2/f68 star labels at 14/128 against 4.34 expected (p = 0.0001), 13/128 against 5.26 on the second witness (p = 0.0009), under alternative nulls as well — but threshold-sensitive, half-carried by the koa- and poc- families, and not shown to exceed other sections' openings (p = 0.23/0.28). It constrains; it does not yet connect plants to stars.

What none of the three establishes should be stated with equal clarity. None establishes meaning for any word. None establishes a decipherment, a language, a cipher system, or a composition process. None excludes encoded language, and none excludes visual composition; the space of mechanisms consistent with the constraint list still contains positional allography, abbreviation conventions, per-line-reset cipher states, exemplar copying, verbose homophonic systems, and combinations thereof. The walls are closing in — constraint 2 alone eliminates a large family of simple proposals — but the room is not yet small, and anyone who says otherwise is selling something.

Two methodological morals generalize beyond these three papers. First, **shuffle before you name**: any statistic proposed as evidence of a sequential process must be refit on order-destroyed data before the process is named in a headline. Chunaev's edit mass and Kummervold's coupling both become clearer, in opposite directions, under that single test. Second, **a second witness is not a second definition**: Toppe's rerun changed the page definition over the same transcription, while the independent transcription she did not use is what actually strengthened her claim. Transcription-robustness is cheap to test and expensive to skip.

## 6. Methods and data availability

All tests were run in the ATHENA20 workspace. Gate reports: `KUMMERVOLD_GATES.md`, `TOPPE_GATES.md`, `CHUNAEV_GATES.md`. Scripts and machine-readable results: `kummervold/kummervold_gates.py` with `kummervold/kummervold_gates_results.json`; `toppe/toppe_gates.py` with `toppe/results.txt`; `chunaev/chunaev_gates.py` and `chunaev/run_all.py` with `chunaev/results.json`. Transcriptions: ZL3b-n (primary) and IT2a-n (second witness). Control corpora: ATHENA's Latin (Caesar, printed edition), Italian (Dante), Hebrew Bible, and Greek (Iliad) texts in `corpora/`. Known limitations of our setup, stated where they bite above: EVA-derived 25-sign segmentation approximating Kummervold's 36-sign STA1; no diplomatic medieval Latin corpus, leaving his suspension-mark comparison untested; no v101 transcription, leaving Chunaev's 0.245 figure untested; no Naibbe ciphertext or generator, leaving that comparison untested. Untested is labelled untested throughout; nothing was approximated silently.

## 7. Conclusion

We reviewed three claims the way we would want our own reviewed: definitions recovered exactly, code rewritten independently, second witness run, nulls attacked, credit given where the numbers held. Kummervold's classes, line-bound coupling, and margin rewriting are real. Toppe's herbal/star chunk link is real, pre-registered, and witness-robust. Chunaev's contrasts are real and replicated near-exactly, and his headline statistic does not measure the process it is named for. All three join the constraint list; none joins the exclusion panel; no interpretation is established; no meaning is claimed. The manuscript is still unread. It is, measurably, less unread than it was last week — and that, done honestly and in the open, is the whole programme.

## References

- Chunaev, P. (2026). Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript. arXiv:2612.21159v1. Submitted 13 December 2026. Not peer-reviewed.
- Kummervold, P. E. (2026). Combinatorial grammar without lexical conservation in the Voynich codex. arXiv:2612.17262v1. Submitted 10 December 2026. Not peer-reviewed.
- Toppe, E. R. (2026). Voynich herbal pages share rare spellings with star labels. Zenodo. doi:10.5281/zenodo.25142668. 13 December 2026. Self-published; pre-registration committed 2 October 2026. Not peer-reviewed.
- ATHENA gate reports (2026). KUMMERVOLD_GATES.md; TOPPE_GATES.md; CHUNAEV_GATES.md. Phoenix 1, ATHENA20 workspace. Scripts and result files as listed in Section 6.
