# Business insights and recommendations

## Observed results — November 1–30, 2020
Independent calculations on the included CSVs, unfiltered; not a DAX engine execution. Revenue has no verified currency. Sessions are the denominator unless stated otherwise.

| Metric | Value |
|---|---:|
| Events | 274,498 |
| Sessions | 107,210 |
| Distinct users | 78,738 |
| Purchase events | 2,054 |
| Purchasing users | 1,532 |
| Purchase sessions | 1,617 |
| Session conversion | 1.51% |
| User conversion | 1.95% |
| Recorded revenue | 144,260 |
| Purchase revenue coverage (event count) | 97.27% (1,998/2,054) |
| ARPU / ARPPU | 1.83 / 94.16 |
| Sessions per user | 1.36 |

### Findings and priorities

- **Checkout instrumentation:** 4,585 sessions contain checkout, but only 2,201 contain add-to-cart. Of checkout sessions, 3,542 (77.25%) contain no cart event. Of cart sessions, 1,043 (47.39%) also contain checkout; 1,615 of 4,585 checkout sessions (35.22%) also contain purchase. These are co-occurrences, not time-ordered transitions. Audit event capture and alternate checkout paths before redesigning checkout.
- **Revenue quality:** 56 purchase events lack a recorded amount. Coverage measures events, not the percentage of money captured. Reconcile with transaction records if available.
- **Engagement:** 81,352 sessions contain one event; 81,435 (75.96%) have zero observed duration. Raw mean duration is 1.75 minutes and median zero. A zero span does not establish zero time on site. Audit instrumentation and report multi-event observed durations separately.
- **Device:** desktop 909/62,131 purchase sessions (1.46%); mobile 676/42,721 (1.58%); tablet 32/2,358 (1.36%). Mobile is slightly ahead in this sample; assess traffic mix and uncertainty before prioritizing changes.
- **Acquisition:** google / organic contributes 32,901 sessions and 398 purchase sessions (1.21%); store referral contributes 9,071 and 199 (2.19%). Investigate mix and tracking before reallocating spend; spend and causal lift are unavailable.
- **Geography:** United States 722/47,144 (1.53%); India 147/10,136 (1.45%); Canada 135/7,906 (1.71%). These are the three highest-volume countries, not a global conversion ranking. Compare comparable traffic populations and revenue coverage.

## Conditional decision framework
The following actions are hypotheses, not demonstrated causal outcomes. Validate volume, filter context and uncertainty before acting.

| Analytical signal (conditional) | Interpretation to investigate | Suggested action | Success metric |
|---|---|---|---|
| High view-to-cart drop-off | Product discovery or offer mismatch; tracking may also be incomplete | Audit product-page instrumentation and test information/offer presentation | View to Cart Rate |
| High checkout-to-purchase drop-off | Checkout friction or missing events | Audit checkout tracking and usability; test changes | Checkout to Purchase Rate |
| Checkout without cart | Alternate path or tracking gap; not necessarily error | Compare event sequences and supported purchase flows | Checkout Without Cart |
| High activity but low conversion on a device | Possible device-specific friction or traffic mix | Compare OS and comparable sources; investigate checkout | Device Conversion Gap |
| Negative acquisition revenue share gap | Lower revenue share than session share | Check coverage and traffic mix before reallocating resources | Acquisition Revenue Share Gap, Revenue per Session |
| Low acquisition revenue coverage | Incomplete purchase revenue recording | Audit instrumentation and source reconciliation | Acquisition Revenue Coverage |
| High geographic opportunity | High-volume country below selected benchmark | Drill into cities, assess localization and traffic mix | Geo Conversion Gap; sessions with purchase |
| Low geographic efficiency | Below-benchmark recorded revenue per session | Check coverage, currency and conversion before prioritizing | Geo Revenue Efficiency Index |
| Low eligible D1–7 or D8–14 retention | Possible onboarding or repeat-use challenge | Compare mature cohorts and test lifecycle messaging | Retention Rate D1-7 / D8-14 |
| Champions / repeat customers | Candidate audiences for loyalty efforts | Test targeted retention offers with holdout group | Repeat purchase and recorded revenue |
| Reactivation candidates | Eligible customers with low recency score after higher-priority rules | Test reactivation messaging; verify reference date | Return and purchase rates |

## Future findings log
For each finding record: report page; selected dates and filters; numerator/denominator; KPI value; comparison value; sample size; coverage; interpretation; alternative explanations; proposed action; owner; validation or experiment result. Reconcile the baseline values above against Desktop after refresh; do not infer causal winners from descriptive rates.
