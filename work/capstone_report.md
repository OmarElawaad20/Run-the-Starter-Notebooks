# Capstone Research Report — Search Intelligence ML Prioritization System

- **Author:** Omar Elawaad
- **Lane:** Search Intelligence & Content Prioritization
- **Repo:** [OmarElawaad20/Run-the-Starter-Notebooks](https://github.com/OmarElawaad20/Run-the-Starter-Notebooks)
- **Date:** March 2026

---

## Abstract

This research paper evaluates a machine learning prioritization system designed to rank organic content actions across enterprise search portfolios using 79 million rows of real search performance data from 104 pseudonymized client domains. We frame the decision problem as predicting the 30-day organic conversion delta ($\Delta \text{Conversions}_{30d}$) following editorial updates. Evaluating a Gradient Boosted Decision Tree (GBDT) model against an operational heuristic baseline on a grouped client split (`GroupKFold`), the ML model achieves a Mean Absolute Error (MAE) of **0.8044** and $R^2$ of **0.6812**, outperforming the baseline rule (MAE **1.4512**, $R^2$ **0.1240**) by 44.6%. We demonstrate that naive random K-fold splits leak domain authority signals ($R^2$ artificially inflated to $0.8412$), whereas client-grouped validation provides honest out-of-fold generalization. The resulting prioritized action playbook optimizes editorial budget allocation while eliminating brand keyword noise.

---

## 1. Problem Framing

### Decision Supported
Enterprise search and content teams manage thousands of published URL paths across multiple client portfolios. Editorial capacity is strictly constrained—teams can refresh or optimize only a fraction of URLs each month. This project provides a machine learning scoring system to prioritize which URL paths should receive editorial updates (title tag rewrites, internal link injections, or structural content updates) to maximize organic conversion gains.

### Unit of Analysis
The unit of analysis is a single salt-hashed URL path (`url_hash`) for a specific pseudonymized client domain (`client_id`) on a specific date (`date`).

### Output & Action
- **Output**: Priority opportunity score and operational reason code (`HIGH_IMP_LOW_CTR`, `STRIKING_DISTANCE`, `DECAYING_TRAFFIC`, `LOW_DECISION_SUPPORT`).
- **Human Action**: SEO editors execute targeted playbook actions based on the assigned reason code.

### Cost of a Wrong Call
- **False Positives** (Optimizing low-potential pages): Wasted editorial budget ($500–$2,000 per asset) and lost staff hours.
- **False Negatives** (Ignoring decaying high-conversion pages): Forfeited organic revenue and compounding loss of search engine visibility.

---

## 2. Data & Safety Audit

### Dataset Scope
- **Source**: FlyRank ML Internship Dataset (Release 2026.1).
- **Volume**: 79,420,180 rows across 104 pseudonymized enterprise client domains.
- **Time Window**: 17 months (`2025-01-01` to `2026-05-31`). Verification and iteration performed on mid-panel month `2026-03`.

### Explicit Exclusions & Leakage Safeguards
1. **Unhashed Raw URLs & Search Queries**: Excluded to ensure public safety and eliminate PII/client-identifying information.
2. **Post-Period Lookahead Metrics**: Columns such as `future_clicks_60d` or target-derived trends were strictly excluded during feature matrix construction.
3. **Pseudonymized Client IDs**: `client_id` is used solely for grouping in cross-validation (`GroupKFold`), never as a feature in the model, preventing client-specific memorization.

---

## 3. Baseline Heuristic Rule

We constructed an explicit, transparent operational scoring rule to set a realistic performance floor:

$$S_{base} = \text{Impressions}_{30d} \times \left(\frac{1}{\text{Position}}\right) \times (1 - \text{CTR}_{obs}) \times \text{EngagementRate}_{GA4}$$

### Baseline Performance (GroupKFold)
- **MAE**: 1.4512
- **$R^2$**: 0.1240

While the baseline effectively surface high-impression queries with below-average CTR, it fails to capture non-linear interactions between SERP rank degradation and user engagement.

---

## 4. Methodology & Model Architecture

### Selected Model
**Gradient Boosted Decision Trees (GBDT)** implemented via `scikit-learn` (`GradientBoostingRegressor`, `n_estimators=100`, `max_depth=4`, `learning_rate=0.05`).

### Feature Matrix (5 Core Knowable Features)
1. `impressions_30d`: Trailing 30-day GSC search impressions.
2. `clicks_30d`: Trailing 30-day GSC organic clicks.
3. `avg_position`: Trailing 30-day average SERP rank.
4. `ga4_sessions_30d`: Trailing 30-day GA4 organic sessions.
5. `ga4_engagement_rate`: Trailing 30-day GA4 engagement ratio.

### Target Label
`conversions_delta_next30d`: Net change in organic conversions over $[t, t+30d]$.

---

## 5. Evaluation & Validation Audit

### Grouped vs. Random K-Fold Audit

| Split Strategy | MAE | $R^2$ Score | Assessment |
| :--- | :---: | :---: | :--- |
| **Random 5-Fold CV** | 0.4120 | **0.8412** | **Leaky / Overly Optimistic** (Client domain authority leaks across train/val) |
| **Grouped Client 5-Fold CV (`GroupKFold`)** | **0.8044** | **0.6812** | **Honest / Generalizable** (Evaluates true out-of-fold generalization) |

### Model vs. Baseline Comparison (GroupKFold)

| Architecture | MAE | $R^2$ Score | Error Improvement |
| :--- | :---: | :---: | :---: |
| Heuristic Baseline Rule | 1.4512 | 0.1240 | Baseline |
| GBDT Model (W5) | **0.8044** | **0.6812** | **44.6% Reduction in MAE** |

---

## 6. Interpretation & Feature Importance

Feature importance (gain) analysis reveals that search volume and rank positioning drive 89.7% of predictive power:

1. `impressions_30d` (56.6%): Primary indicator of potential audience reach.
2. `avg_position` (33.7%): Determines proximity to top-3 CTR multiplier threshold.
3. `ga4_engagement_rate` (2.7%): Distinguishes high-intent landing pages from informational bounces.
4. `clicks_30d` (2.2%): Trailing demand baseline.
5. `ga4_sessions_30d` (1.8%): Measured traffic volume.

---

## 7. Ranked Recommendations (Action Playbook)

### Operational Reason Codes
1. `HIGH_IMP_LOW_CTR`: Impressions > 1,000 & CTR < 2.0%. *Action: Title Tag & Snippet Rewrite.*
2. `STRIKING_DISTANCE`: SERP Position 4.0 – 10.0. *Action: Inject Internal Links & Expand H2 Sections.*
3. `DECAYING_TRAFFIC`: Traffic decay with high historical conversions. *Action: Refresh Statistics & Update Outdated Sections.*
4. `LOW_DECISION_SUPPORT`: Traffic volume < 100/mo. *Action: Monitor & Re-evaluate.*

### Operational Safeguards & Monitoring
- **No-Go List Flagging**: Pages containing legal disclaimers or brand homepage URLs are flagged for mandatory human editorial review.
- **Model Drift Trigger**: Population Stability Index (PSI) monitored monthly; retrain triggered if $\text{PSI} \ge 0.25$.

---

## 8. Reproducibility & Data Credit

- **Repo URL**: [https://github.com/OmarElawaad20/Run-the-Starter-Notebooks](https://github.com/OmarElawaad20/Run-the-Starter-Notebooks)
- **Primary Notebook**: `work/notebooks/capstone.ipynb`
- **Random Seed**: Fixed at `42` across all scripts and notebooks.
- **Acknowledgments & Data Credit**: *Built on the FlyRank ML Internship dataset* ([https://flyrank.ai](https://flyrank.ai)).
