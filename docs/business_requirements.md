# Business requirements and analytical scope

## Overview
A Persian-language e-commerce behavioral analytics report integrating event-level activity and session-level summaries. Intended to support product, growth, marketing and customer analytics decisions. These stakeholder roles and requirements are inferred from the implemented report, not supplied stakeholder specifications.

| Area | Business question | Implemented evidence |
|---|---|---|
| Executive overview | How much activity, conversion and recorded revenue is observed? | Users, sessions, session conversion, revenue, daily charts |
| Revenue | How does recorded revenue vary over time and traffic medium? | ARPU, ARPPU, cumulative revenue, event-level revenue/session |
| Funnel | Where do sessions lack the next expected behavior? | Stage counts, overlap-based drop-offs, checkout without cart |
| Engagement | How do duration and activity vary by purchase status and device? | Duration groups, mean/median, events/session |
| Segmentation | Which eligible customers have recent, repeated or high-value purchases? | RFM scores and segments, customer/revenue shares |
| Retention | Do first-observed session cohorts return in days 1–7 or 8–14? | Eligible/returned cohorts and rates |
| Device | Which device categories and operating systems convert differently? | Session share, conversion gap, checkout-to-purchase |
| Geography | Which countries show relative conversion and monetization opportunities? | Efficiency index, gaps, opportunity sessions, city drill-through |
| Acquisition | Which traffic media have higher revenue share than session share? | Attribution, share gap, conversion gap, coverage |

## Scope boundaries
No product/SKU dimension, order ID, campaign spend, cost, margin, refund, inventory or experiment assignment is present in the imported schema. The report cannot establish SKU performance, verified order counts, profit, CAC, ROAS, causal lift or lifetime value. The supplied data cover November 1–30, 2020. The original dataset source has been identified as the Google Analytics 4 Obfuscated Sample Ecommerce Dataset. However, the exact extraction lineage, currency conventions, redistribution permissions and upstream session construction have not been independently verified. Recorded revenue is not necessarily complete commercial revenue.

## Proposed acceptance criteria
All seven source files refresh; keys are unique at declared dimension grains; fact rows reconcile to source totals; measures match independently computed samples; date filters and drill-through behave as documented; missing revenue and cohort eligibility are disclosed. These criteria are proposed, not certified as passed.

## Desktop Test Status

A local Power BI Desktop smoke test confirmed that the PBIP project opens and refreshes successfully after DataFolder configuration in the author's Windows environment.This confirms the basic project opening and refresh workflow. The full proposed acceptance criteria, including DAX reconciliation, filter behavior and drill-through validation, have not yet been certified as passed.