# Graph Report - DomainAnalyser  (2026-12-07)

## Corpus Check
- Corpus is ~10,925 words - fits in a single context window. You may not need a graph.

## Summary
- 86 nodes · 101 edges · 11 communities (9 shown, 2 thin omitted)
- Extraction: 75% EXTRACTED · 24% INFERRED · 1% AMBIGUOUS · INFERRED: 24 edges (avg confidence: 0.82)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Domain DNS Inventory
- Name-based Features
- Website Checker App
- Content-based Features
- LR Coefficients & Infrastructure
- WHOIS Scan Pipeline
- Brand Owner & Findings
- Confusion Matrix Evaluation
- Probability Calibration
- Old vs New Precision-Recall

## God Nodes (most connected - your core abstractions)
1. `Name features group` - 12 edges
2. `Domain DNS Records List (domains.txt)` - 11 edges
3. `Content features group` - 11 edges
4. `LR Coefficients Chart: What pushes a domain towards impersonation` - 8 edges
5. `Registered Candidate Domains` - 7 edges
6. `WHOIS Lookup Check` - 5 edges
7. `Out-of-fold Confusion Matrix (figure)` - 5 edges
8. `check_website()` - 4 edges
9. `Trial Domain List (trial.txt)` - 4 edges
10. `Reliability of P(impersonator) - Calibration Plot` - 4 edges

## Surprising Connections (you probably didn't know these)
- `DomainAnalysis (README)` --conceptually_related_to--> `Domain DNS Records List (domains.txt)`  [INFERRED]
  README.md → DOMAINS/domains.txt
- `Trial Domain List (trial.txt)` --shares_data_with--> `Domain DNS Records List (domains.txt)`  [INFERRED]
  DOMAINS/trial.txt → DOMAINS/domains.txt
- `Trial Domain List (trial.txt)` --references--> `Direct Brand Lookalike Domains`  [EXTRACTED]
  DOMAINS/trial.txt → DOMAINS/domains.txt
- `Trial Domain List (trial.txt)` --references--> `DNSSEC DS/RRSIG Records`  [EXTRACTED]
  DOMAINS/trial.txt → DOMAINS/domains.txt
- `Trial Domain List (trial.txt)` --references--> `delhi-maruti-643568360.click`  [EXTRACTED]
  DOMAINS/trial.txt → DOMAINS/domains.txt

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Brand-abuse risk signals in domain list** — domains_domains_brand_lookalike_domains, domains_domains_parked_expired_nameservers, domains_domains_delhi_maruti_click, domains_domains_xyz_tld_domains [INFERRED 0.75]
- **Lookalike domain generation -> WHOIS check -> registration classification** — pncoutput_domain_permutation, pncoutput_whois_lookup, pncoutput_registered_domains, pncoutput_unregistered_none [INFERRED 0.85]
- **Ownership signals of registered domains** — pncoutput_maruti_suzuki_india_limited, pncoutput_parked_for_sale_domains, pncoutput_privacy_redaction, pncoutput_third_party_suzuki_entities, pncoutput_recently_registered_lookalikes [INFERRED 0.75]
- **Strongest impersonator-direction features** — artifacts_coefficients_car_words, artifacts_coefficients_residual_empty, artifacts_coefficients_len_sld, artifacts_coefficients_residual_len, artifacts_coefficients_has_both_brands [EXTRACTED 1.00]
- **Namesake-direction (negative) features** — artifacts_coefficients_n_hyphens, artifacts_coefficients_has_maruti, artifacts_coefficients_max_sim_to_official, artifacts_coefficients_redirects_offsite, artifacts_coefficients_parked_markers [EXTRACTED 1.00]
- **Domain risk label space (namesake/parked/impersonator)** — artifacts_confusion_matrix_namesake_class, artifacts_confusion_matrix_parked_class, artifacts_confusion_matrix_impersonator_class [EXTRACTED 1.00]
- **Old rule vs LR score comparison on impersonator detection** — artifacts_old_vs_new_old_rule_score, artifacts_old_vs_new_lr_risk_score, artifacts_old_vs_new_impersonator_detection, artifacts_old_vs_new_average_precision [EXTRACTED 1.00]

## Communities (11 total, 2 thin omitted)

### Community 0 - "Domain DNS Inventory"
Cohesion: 0.24
Nodes (13): Direct Brand Lookalike Domains, delhi-maruti-643568360.click, DNSSEC DS/RRSIG Records, Domain DNS Records List (domains.txt), Hosting / DNS Nameserver Providers, .info Suzuki-keyword Domains, Japanese Suzuki-surname Business Domains, Malformed / Concatenated Records (+5 more)

### Community 1 - "Name-based Features"
Cohesion: 0.20
Nodes (11): digit_ratio (+0.09), has_both_brands (+0.47), has_lure_word (+0.21), has_maruti (-0.09), has_model_name (+0.17), has_suzuki (+0.30), len_sld (+0.58), max_sim_to_official (-0.03) (+3 more)

### Community 3 - "Content-based Features"
Cohesion: 0.22
Nodes (10): commerce_hits (+0.15), Content features group, has_form (+0.02), has_password (+0.22), https_ok (+0.07), live (+0.33), log_brand_mentions (+0.45), log_model_mentions (+0.43) (+2 more)

### Community 4 - "LR Coefficients & Infrastructure"
Cohesion: 0.32
Nodes (8): car_words (+0.83, strongest), LR Coefficients Chart: What pushes a domain towards impersonation, Impersonator vs Namesake classification, Infrastructure features group, Logistic Regression Model, n_hyphens (-0.43, strongest namesake signal), ns_parking (+0.05), Zero-weight features (links_official, age_missing, content_unknown, whois_private, tld_risky, whois_ns_count, log_age_days)

### Community 5 - "WHOIS Scan Pipeline"
Cohesion: 0.29
Nodes (8): Keyword Permutation Domain Generation, EPP Domain Status Codes, Registrars Observed, Suspicious Domains Found List, Unresolved / None WHOIS Results, WHOIS Record Fields, WHOIS Lookup Check, PnC WHOIS Scan Output (pncoutput.txt)

### Community 6 - "Brand Owner & Findings"
Cohesion: 0.43
Nodes (7): Maruti Suzuki India Limited (legitimate owner), marutisuzuki.com (official domain), Parked / For-Sale Domains, Registrant Privacy Redaction, Recently Registered Lookalikes (notable findings), Registered Candidate Domains, Unrelated Suzuki/Car Entities

### Community 7 - "Confusion Matrix Evaluation"
Cohesion: 0.40
Nodes (6): Out-of-fold Confusion Matrix (figure), Impersonator Class, Logistic Regression Domain-Risk Classifier, Namesake Class, Out-of-fold (cross-validated) Evaluation, Parked Class

### Community 8 - "Probability Calibration"
Cohesion: 0.50
Nodes (5): Logistic Regression domain-risk model, Over-prediction of impersonator risk, P(impersonator) predicted probability, Perfectly calibrated reference line, Reliability of P(impersonator) - Calibration Plot

### Community 9 - "Old vs New Precision-Recall"
Cohesion: 0.50
Nodes (5): Average Precision (AP), Impersonator Domain Detection, LR Risk Score, Old Rule Score, Finding impersonators: precision vs recall (old vs new)

## Ambiguous Edges - Review These
- `Parked / For-Sale Domains` → `Recently Registered Lookalikes (notable findings)`  [AMBIGUOUS]
  pncoutput.txt · relation: conceptually_related_to

## Knowledge Gaps
- **29 isolated node(s):** `Malformed / Concatenated Records`, `DomainAnalysis (README)`, `Unresolved / None WHOIS Results`, `Registrars Observed`, `EPP Domain Status Codes` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 36 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LR Coefficients Chart: What pushes a domain towards impersonation` connect `LR Coefficients & Infrastructure` to `Name-based Features`, `Content-based Features`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Domain DNS Records List (domains.txt)` (e.g. with `Trial Domain List (trial.txt)` and `DomainAnalysis (README)`) actually correct?**
  _`Domain DNS Records List (domains.txt)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Malformed / Concatenated Records`, `DomainAnalysis (README)`, `Unresolved / None WHOIS Results` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Name features group` connect `Name-based Features` to `LR Coefficients & Infrastructure`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Why does `Content features group` connect `Content-based Features` to `LR Coefficients & Infrastructure`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Parked / For-Sale Domains` and `Recently Registered Lookalikes (notable findings)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._