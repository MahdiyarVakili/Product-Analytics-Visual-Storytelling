# KPI definitions and DAX reference

Every explicit measure from the reviewed model is reproduced below (metadata omitted). Counts are row counts unless DISTINCTCOUNT is used. DIVIDE returns blank for zero denominators unless an alternate value is supplied. Filter context applies unless explicitly modified.

## Interpretation rules
- Event revenue and session-attributed revenue use different populations. ARPU/ARPPU use event-based users; executive Total Users uses session-based distinct customers.
- Funnel counts are independent stage-presence counts; transition rates use intersections, not time-ordered paths. Drop-off = prior stage count minus intersection, divided by prior stage count.
- Returning Users means more than one session in current filter context, not a historical acquisition cohort.
- Average/median duration exclude Is_Extreme_Session = 1 (only flag 0 included); other counts do not necessarily exclude extreme sessions.
- Share gaps and conversion gaps are percentage points (multiply fractional differences by 100). ALLSELECTED establishes a selected-population benchmark, not an external target.
- Retention uses first observed session date with date filters removed but other filters retained; only nonblank customer keys qualify. Eligibility requires at least 7 or 14 days before the overall last observed session date; returns are inclusive days 1–7 or 8–14, not exact-day retention. Other dimension filters remain on return activity.
- RFM frequency = number of purchase sessions, monetary = purchase-event revenue sum, recency = days from last purchase date to 2020-12-01. Eligibility requires frequency > 0 and nonblank monetary. R scores 5/4/3/2/1 at <=6/12/18/24/>24 days; F capped at 5; M uses inclusive P20/P40/P60/P80 cutoffs over eligible customers. Composite = 100R + 10F + M. Segment precedence: non-purchasing, missing revenue, Champions (R>=4,F>=2,M>=4), Repeat (F>=2), High Value (M>=4), Recent (R>=4), Reactivation (R<=2), Regular. See dictionary for exact formulas.
- RFM Customer Share and Revenue Share remove both English and Persian segment filters; older Segment Share measures remove English segment only. RFM totals use static customer monetary, while Segment Revenue references event Total Revenue.
- Geo opportunity is a nonnegative country-level scenario: sessions × (selected benchmark rate − local rate), not forecasted incremental sales. Revenue efficiency is local attributed revenue/session divided by selected geography benchmark.
- Revenue coverage = matched purchase events with nonblank revenue / matched purchase events, not proportion of money captured. Zero revenue counts as recorded.

## Measure inventory

| Home table | Count |
|---|---:|
| Dim_Customers | 13 |
| Dim_Geography | 1 |
| Fact_Events | 13 |
| Fact_Sessions | 56 |
| Total | 83 |

## Dim_Customers

### RFM Customers

```dax
'RFM Customers' =
			
			CALCULATE(
			    COUNTROWS(Dim_Customers),
			    Dim_Customers[Customer Status] = "RFM Eligible"
			)
```

### Average Recency

```dax
'Average Recency' =
			
			CALCULATE(
			    AVERAGE(Dim_Customers[Recency]),
			    Dim_Customers[Customer Status] = "RFM Eligible"
			)
```

### Average Frequency

```dax
'Average Frequency' =
			
			CALCULATE(
			    AVERAGE(Dim_Customers[Frequency]),
			    Dim_Customers[Customer Status] = "RFM Eligible"
			)
```

### Average Monetary

```dax
'Average Monetary' =
			
			CALCULATE(
			    AVERAGE(Dim_Customers[Monetary]),
			    Dim_Customers[Customer Status] = "RFM Eligible"
			)
```

### Segment Customers

```dax
'Segment Customers' =
			
			COUNTROWS(Dim_Customers)
```

### Segment Customer Share

```dax
'Segment Customer Share' =
			
			DIVIDE(
			    [Segment Customers],
			    CALCULATE(
			        [Segment Customers],
			        ALL(Dim_Customers[Customer Segment])
			    )
			)
```

### Segment Revenue

```dax
'Segment Revenue' =
			
			[Total Revenue]
```

### Segment Average Revenue

```dax
'Segment Average Revenue' =
			
			AVERAGE(Dim_Customers[Monetary])
```

### Segment Revenue Share

```dax
'Segment Revenue Share' =
			
			DIVIDE(
			    [Segment Revenue],
			    CALCULATE(
			        [Segment Revenue],
			        ALL(Dim_Customers[Customer Segment])
			    )
			)
```

### RFM Segment Share

```dax
'RFM Segment Share' =
			
			DIVIDE(
			    [RFM Customers],
			    CALCULATE(
			        [RFM Customers],
			        REMOVEFILTERS(Dim_Customers[Customer Segment])
			    )
			)
```

### RFM Total Revenue

```dax
'RFM Total Revenue' =
			
			CALCULATE(
			    SUM(Dim_Customers[Monetary]),
			    Dim_Customers[Customer Status] = "RFM Eligible"
			)
```

### RFM Customer Share

```dax
'RFM Customer Share' =
			
			DIVIDE(
			    [RFM Customers],
			    CALCULATE(
			        [RFM Customers],
			        REMOVEFILTERS(
			            Dim_Customers[Customer Segment],
			            Dim_Customers[Customer_Segment_FA]
			        )
			    )
			)
```

### RFM Revenue Share

```dax
'RFM Revenue Share' =
			
			DIVIDE(
			    [RFM Total Revenue],
			    CALCULATE(
			        [RFM Total Revenue],
			        REMOVEFILTERS(
			            Dim_Customers[Customer Segment],
			            Dim_Customers[Customer_Segment_FA]
			        )
			    )
			)
```

## Dim_Geography

### Geo Drillthrough City Title

```dax
'Geo Drillthrough City Title' = IF(HASONEVALUE(Dim_Geography[Country_FA]), "جزئیات شهرهای " & SELECTEDVALUE(Dim_Geography[Country_FA]), "جزئیات شهرها")
```

## Fact_Events

### Total Events

```dax
'Total Events' =
			
			COUNTROWS(Fact_Events)
```

### Purchase Events

```dax
'Purchase Events' =
			
			CALCULATE(
			    [Total Events],
			    Fact_Events[Event_Name] = "purchase"
			)
```

### Total Revenue

```dax
'Total Revenue' =
			
			SUM(Fact_Events[Purchase_Revenue])
```

### Purchasing Users

```dax
'Purchasing Users' =
			
			CALCULATE(
			    DISTINCTCOUNT(Fact_Events[Customer_Key]),
			    Fact_Events[Event_Name] = "purchase"
			)
```

### User Conversion Rate

```dax
'User Conversion Rate' =
			
			DIVIDE(
			    [Purchasing Users],
			    DISTINCTCOUNT(Fact_Events[Customer_Key])
			)
```

### ARPU

```dax
ARPU =
			
			DIVIDE(
			    [Total Revenue],
			    DISTINCTCOUNT(Fact_Events[Customer_Key])
			)
```

### ARPPU

```dax
ARPPU =
			
			DIVIDE(
			    [Total Revenue],
			    [Purchasing Users]
			)
```

### Revenue per Session

```dax
'Revenue per Session' =
			
			DIVIDE(
			    [Total Revenue],
			    DISTINCTCOUNT(Fact_Events[Session_ID])
			)
```

### Purchases with Recorded Revenue

```dax
'Purchases with Recorded Revenue' =
			
			CALCULATE(
			    [Purchase Events],
			    NOT ISBLANK(Fact_Events[Purchase_Revenue])
			)
```

### Average Purchase Event Value

```dax
'Average Purchase Event Value' =
			
			DIVIDE(
			    [Total Revenue],
			    [Purchases with Recorded Revenue]
			)
```

### Total Purchased Items

```dax
'Total Purchased Items' =
			
			CALCULATE(
			    SUM(Fact_Events[Total_Item_Quantity]),
			    Fact_Events[Event_Name] = "purchase"
			)
```

### Revenue per Item

```dax
'Revenue per Item' =
			
			DIVIDE(
			    [Total Revenue],
			    [Total Purchased Items]
			)
```

### Cumulative Revenue

```dax
'Cumulative Revenue' =
			VAR LastVisibleDate = MAX(Dim_Date[Date])
			RETURN
			    CALCULATE(
			        [Total Revenue],
			        FILTER(ALLSELECTED(Dim_Date[Date]), Dim_Date[Date] <= LastVisibleDate)
			    )
```

## Fact_Sessions

### Total Sessions

```dax
'Total Sessions' =
			
			COUNTROWS(Fact_Sessions)
```

### Total Users

```dax
'Total Users' =
			
			DISTINCTCOUNT(Fact_Sessions[Customer_Key])
```

### Sessions with Purchase

```dax
'Sessions with Purchase' =
			
			CALCULATE(
			    [Total Sessions],
			    Fact_Sessions[Has_purchase] = 1
			)
```

### Session Conversion Rate

```dax
'Session Conversion Rate' =
			
			DIVIDE(
			    [Sessions with Purchase],
			    [Total Sessions],
			    0
			)
```

### Sessions - View Item

```dax
'Sessions - View Item' =
			
			CALCULATE(
			    COUNTROWS(Fact_Sessions),
			    Fact_Sessions[Has_view_item] = 1
			)
```

### Sessions - Add to Cart

```dax
'Sessions - Add to Cart' =
			
			CALCULATE(
			    COUNTROWS(Fact_Sessions),
			    Fact_Sessions[Has_add_to_cart] = 1
			)
```

### Sessions - Begin Checkout

```dax
'Sessions - Begin Checkout' =
			
			CALCULATE(
			    COUNTROWS(Fact_Sessions),
			    Fact_Sessions[Has_begin_checkout] = 1
			)
```

### Sessions - Purchase

```dax
'Sessions - Purchase' =
			
			CALCULATE(
			    COUNTROWS(Fact_Sessions),
			    Fact_Sessions[Has_purchase] = 1
			)
```

### View to Cart Rate

```dax
'View to Cart Rate' =
			
			DIVIDE(
			    [View and Cart Sessions],
			    [Sessions - View Item]
			)
```

### Cart to Checkout Rate

```dax
'Cart to Checkout Rate' =
			
			DIVIDE(
			    [Cart and Checkout Sessions],
			    [Sessions - Add to Cart]
			)
```

### Checkout to Purchase Rate

```dax
'Checkout to Purchase Rate' =
			
			DIVIDE(
			    [Checkout and Purchase Sessions],
			    [Sessions - Begin Checkout]
			)
```

### View to Purchase Rate

```dax
'View to Purchase Rate' =
			
			DIVIDE(
			    [View and Purchase Sessions],
			    [Sessions - View Item]
			)
```

### Cart and Checkout Sessions

```dax
'Cart and Checkout Sessions' =
			
			CALCULATE(
			    [Total Sessions],
			    Fact_Sessions[Has_add_to_cart] = 1,
			    Fact_Sessions[Has_begin_checkout] = 1
			)
```

### Checkout Without Cart

```dax
'Checkout Without Cart' =
			
			CALCULATE(
			    [Total Sessions],
			    Fact_Sessions[Has_begin_checkout] = 1,
			    Fact_Sessions[Has_add_to_cart] = 0
			)
```

### Purchase Without Checkout

```dax
'Purchase Without Checkout' =
			
			CALCULATE(
			    [Total Sessions],
			    Fact_Sessions[Has_purchase] = 1,
			    Fact_Sessions[Has_begin_checkout] = 0
			)
```

### Cart Without View

```dax
'Cart Without View' =
			
			CALCULATE(
			    [Total Sessions],
			    Fact_Sessions[Has_add_to_cart] = 1,
			    Fact_Sessions[Has_view_item] = 0
			)
```

### View and Cart Sessions

```dax
'View and Cart Sessions' =
			
			CALCULATE(
			    [Total Sessions],
			    Fact_Sessions[Has_view_item] = 1,
			    Fact_Sessions[Has_add_to_cart] = 1
			)
```

### Checkout and Purchase Sessions

```dax
'Checkout and Purchase Sessions' =
			
			CALCULATE(
			    [Total Sessions],
			    Fact_Sessions[Has_begin_checkout] = 1,
			    Fact_Sessions[Has_purchase] = 1
			)
```

### View and Purchase Sessions

```dax
'View and Purchase Sessions' =
			
			CALCULATE(
			    [Total Sessions],
			    Fact_Sessions[Has_view_item] = 1,
			    Fact_Sessions[Has_purchase] = 1
			)
```

### Sessions per User

```dax
'Sessions per User' =
			
			DIVIDE([Total Sessions], [Total Users])
```

### Events per Session

```dax
'Events per Session' =
			
			DIVIDE([Total Events], [Total Sessions])
```

### Events per User

```dax
'Events per User' =
			
			DIVIDE([Total Events], [Total Users])
```

### Returning Users

```dax
'Returning Users' =
			
			COUNTROWS(
			    FILTER(
			        VALUES(Fact_Sessions[Customer_Key]),
			        CALCULATE([Total Sessions]) > 1
			    )
			)
```

### Returning User Rate

```dax
'Returning User Rate' =
			
			DIVIDE([Returning Users], [Total Users])
```

### Single Session Users

```dax
'Single Session Users' =
			
			[Total Users] - [Returning Users]
```

### Average Session Duration

```dax
'Average Session Duration' =
			
			CALCULATE(
			    AVERAGE(Fact_Sessions[Session_Duration_Minutes]),
			    Fact_Sessions[Is_Extreme_Session] = 0
			)
```

### Funnel Sessions

```dax
'Funnel Sessions' =
			
			SWITCH(
			    SELECTEDVALUE(Funnel_Stages[Stage_ID]),
			
			    1, CALCULATE(
			        [Total Sessions],
			        Fact_Sessions[Has_session_start] = 1
			    ),
			
			    2, [Sessions - View Item],
			
			    3, [Sessions - Add to Cart],
			
			    4, [Sessions - Begin Checkout],
			
			    5, [Sessions - Purchase]
			)
```

### Session to View Drop-off Rate

```dax
'Session to View Drop-off Rate' =
			
			VAR StartedSessions =
			    CALCULATE(
			        [Total Sessions],
			        Fact_Sessions[Has_session_start] = 1
			    )
			VAR StartedAndViewedSessions =
			    CALCULATE(
			        [Total Sessions],
			        Fact_Sessions[Has_session_start] = 1,
			        Fact_Sessions[Has_view_item] = 1
			    )
			RETURN
			    DIVIDE(
			        StartedSessions - StartedAndViewedSessions,
			        StartedSessions
			    )
```

### View to Cart Drop-off Rate

```dax
'View to Cart Drop-off Rate' =
			
			DIVIDE(
			    [Sessions - View Item] - [View and Cart Sessions],
			    [Sessions - View Item]
			)
```

### Cart to Checkout Drop-off Rate

```dax
'Cart to Checkout Drop-off Rate' =
			
			DIVIDE(
			    [Sessions - Add to Cart] - [Cart and Checkout Sessions],
			    [Sessions - Add to Cart]
			)
```

### Checkout to Purchase Drop-off Rate

```dax
'Checkout to Purchase Drop-off Rate' =
			
			DIVIDE(
			    [Sessions - Begin Checkout] - [Checkout and Purchase Sessions],
			    [Sessions - Begin Checkout]
			)
```

### Average Session Events

```dax
'Average Session Events' =
			
			AVERAGE(Fact_Sessions[Total_Events])
```

### Median Session Duration

```dax
'Median Session Duration' =
			
			CALCULATE(
			    MEDIAN(Fact_Sessions[Session_Duration_Minutes]),
			    Fact_Sessions[Is_Extreme_Session] = 0
			)
```

### Acquisition Recorded Revenue

```dax
'Acquisition Recorded Revenue' =
			VAR SessionKeys = SUMMARIZE(Fact_Sessions, Fact_Sessions[Customer_Key], Fact_Sessions[Session_ID])
			RETURN
			    CALCULATE(
			        SUM(Fact_Events[Purchase_Revenue]),
			        REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Traffic),
			        REMOVEFILTERS(Dim_Device), REMOVEFILTERS(Dim_Geography),
			        REMOVEFILTERS(Dim_Customers),
			        TREATAS(SessionKeys, Fact_Events[Customer_Key], Fact_Events[Session_ID]),
			        Fact_Events[Event_Name] = "purchase"
			    )
```

### Acquisition Revenue per Session

```dax
'Acquisition Revenue per Session' = DIVIDE([Acquisition Recorded Revenue], [Total Sessions])
```

### Acquisition Session Share

```dax
'Acquisition Session Share' = DIVIDE([Total Sessions], CALCULATE([Total Sessions], ALLSELECTED(Dim_Traffic)))
```

### Acquisition Revenue Share

```dax
'Acquisition Revenue Share' = DIVIDE([Acquisition Recorded Revenue], CALCULATE([Acquisition Recorded Revenue], ALLSELECTED(Dim_Traffic)))
```

### Acquisition Revenue Share Gap

```dax
'Acquisition Revenue Share Gap' =
			VAR RevenueShare = [Acquisition Revenue Share]
			VAR SessionShare = [Acquisition Session Share]
			RETURN IF(NOT ISBLANK(RevenueShare) && NOT ISBLANK(SessionShare), (RevenueShare - SessionShare) * 100)
```

### Acquisition Conversion Gap

```dax
'Acquisition Conversion Gap' =
			VAR BaseSessions = CALCULATE([Total Sessions], ALLSELECTED(Dim_Traffic))
			VAR BaseRate = CALCULATE([Session Conversion Rate], ALLSELECTED(Dim_Traffic))
			RETURN IF([Total Sessions] > 0 && BaseSessions > 0, ([Session Conversion Rate] - BaseRate) * 100)
```

### Acquisition Revenue Coverage

```dax
'Acquisition Revenue Coverage' =
			VAR SessionKeys = SUMMARIZE(Fact_Sessions, Fact_Sessions[Customer_Key], Fact_Sessions[Session_ID])
			VAR PurchaseCount = CALCULATE([Purchase Events], REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Traffic), REMOVEFILTERS(Dim_Device), REMOVEFILTERS(Dim_Geography), REMOVEFILTERS(Dim_Customers), TREATAS(SessionKeys, Fact_Events[Customer_Key], Fact_Events[Session_ID]))
			VAR RecordedCount = CALCULATE([Purchases with Recorded Revenue], REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Traffic), REMOVEFILTERS(Dim_Device), REMOVEFILTERS(Dim_Geography), REMOVEFILTERS(Dim_Customers), TREATAS(SessionKeys, Fact_Events[Customer_Key], Fact_Events[Session_ID]))
			RETURN DIVIDE(COALESCE(RecordedCount, 0), PurchaseCount)
```

### Device Session Share

```dax
'Device Session Share' = DIVIDE([Total Sessions], CALCULATE([Total Sessions], ALLSELECTED(Dim_Device)))
```

### Device Conversion Gap

```dax
'Device Conversion Gap' =
			VAR BaseRate = CALCULATE([Session Conversion Rate], ALLSELECTED(Dim_Device))
			RETURN IF([Total Sessions] > 0, ([Session Conversion Rate] - BaseRate) * 100)
```

### Device Checkout Without Purchase Sessions

```dax
'Device Checkout Without Purchase Sessions' =
			VAR CheckoutSessions = [Sessions - Begin Checkout]
			RETURN IF(CheckoutSessions > 0, CheckoutSessions - COALESCE([Checkout and Purchase Sessions], 0))
```

### Device Recorded Revenue per Session

```dax
'Device Recorded Revenue per Session' = DIVIDE([Acquisition Recorded Revenue], [Total Sessions])
```

### Geo Session Share

```dax
'Geo Session Share' = DIVIDE([Total Sessions], CALCULATE([Total Sessions], ALLSELECTED(Dim_Geography)))
```

### Geo Revenue Share

```dax
'Geo Revenue Share' = DIVIDE([Acquisition Recorded Revenue], CALCULATE([Acquisition Recorded Revenue], ALLSELECTED(Dim_Geography)))
```

### Geo Revenue Efficiency Index

```dax
'Geo Revenue Efficiency Index' =
			VAR BaseRPS = CALCULATE([Acquisition Revenue per Session], ALLSELECTED(Dim_Geography))
			RETURN DIVIDE([Acquisition Revenue per Session], BaseRPS)
```

### Geo Conversion Gap

```dax
'Geo Conversion Gap' =
			VAR BaseRate = CALCULATE([Session Conversion Rate], ALLSELECTED(Dim_Geography))
			RETURN IF([Total Sessions] > 0, ([Session Conversion Rate] - BaseRate) * 100)
```

### Geo Conversion Opportunity Sessions

```dax
'Geo Conversion Opportunity Sessions' =
			
			VAR BaseRate =
			    CALCULATE(
			        [Session Conversion Rate],
			        ALLSELECTED(Dim_Geography)
			    )
			RETURN
			    IF(
			        (
			            ISINSCOPE(Dim_Geography[Country_FA]) ||
			            ISINSCOPE(Dim_Geography[Country])
			        ) &&
			        [Total Sessions] > 0,
			        MAX(
			            0,
			            [Total Sessions] *
			            (BaseRate - [Session Conversion Rate])
			        )
			    )
```

### Retention Cohort Users

```dax
'Retention Cohort Users' =
			VAR SelectedDays = VALUES(Dim_Date[Date])
			VAR Candidates = FILTER(VALUES(Fact_Sessions[Customer_Key]), NOT ISBLANK(Fact_Sessions[Customer_Key]))
			VAR FirstDays = ADDCOLUMNS(Candidates, "@FirstDay",
			    CALCULATE(MINX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date)))
			VAR Cohort = FILTER(FirstDays, NOT ISBLANK([@FirstDay]) && [@FirstDay] IN SelectedDays)
			RETURN COALESCE(COUNTROWS(Cohort), 0)
```

### Retention Eligible D1-7

```dax
'Retention Eligible D1-7' =
			VAR SelectedDays = VALUES(Dim_Date[Date])
			VAR Candidates = FILTER(VALUES(Fact_Sessions[Customer_Key]), NOT ISBLANK(Fact_Sessions[Customer_Key]))
			VAR FirstDays = ADDCOLUMNS(Candidates, "@FirstDay",
			    CALCULATE(MINX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date)))
			VAR Cohort = FILTER(FirstDays, NOT ISBLANK([@FirstDay]) && [@FirstDay] IN SelectedDays)
			VAR LastObserved = CALCULATE(MAXX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Customers), REMOVEFILTERS(Dim_Device), REMOVEFILTERS(Dim_Traffic), REMOVEFILTERS(Dim_Geography))
			VAR Eligible = FILTER(Cohort, [@FirstDay] + 7 <= LastObserved)
			RETURN COALESCE(COUNTROWS(Eligible), 0)
```

### Retention Returned D1-7

```dax
'Retention Returned D1-7' =
			VAR SelectedDays = VALUES(Dim_Date[Date])
			VAR Candidates = FILTER(VALUES(Fact_Sessions[Customer_Key]), NOT ISBLANK(Fact_Sessions[Customer_Key]))
			VAR FirstDays = ADDCOLUMNS(Candidates, "@FirstDay",
			    CALCULATE(MINX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date)))
			VAR Cohort = FILTER(FirstDays, NOT ISBLANK([@FirstDay]) && [@FirstDay] IN SelectedDays)
			VAR LastObserved = CALCULATE(MAXX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Customers), REMOVEFILTERS(Dim_Device), REMOVEFILTERS(Dim_Traffic), REMOVEFILTERS(Dim_Geography))
			VAR Eligible = FILTER(Cohort, [@FirstDay] + 7 <= LastObserved)
			VAR Returned = FILTER(Eligible,
			    VAR FirstDay = [@FirstDay]
			    RETURN CALCULATE(COUNTROWS(Fact_Sessions), FILTER(ALL(Dim_Date), Dim_Date[Date] >= FirstDay + 1 && Dim_Date[Date] <= FirstDay + 7)) > 0)
			RETURN IF(COUNTROWS(Eligible) > 0, COALESCE(COUNTROWS(Returned), 0))
```

### Retention Rate D1-7

```dax
'Retention Rate D1-7' = DIVIDE([Retention Returned D1-7], [Retention Eligible D1-7])
```

### Retention Eligible D8-14

```dax
'Retention Eligible D8-14' =
			VAR SelectedDays = VALUES(Dim_Date[Date])
			VAR Candidates = FILTER(VALUES(Fact_Sessions[Customer_Key]), NOT ISBLANK(Fact_Sessions[Customer_Key]))
			VAR FirstDays = ADDCOLUMNS(Candidates, "@FirstDay",
			    CALCULATE(MINX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date)))
			VAR Cohort = FILTER(FirstDays, NOT ISBLANK([@FirstDay]) && [@FirstDay] IN SelectedDays)
			VAR LastObserved = CALCULATE(MAXX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Customers), REMOVEFILTERS(Dim_Device), REMOVEFILTERS(Dim_Traffic), REMOVEFILTERS(Dim_Geography))
			VAR Eligible = FILTER(Cohort, [@FirstDay] + 14 <= LastObserved)
			RETURN COALESCE(COUNTROWS(Eligible), 0)
```

### Retention Returned D8-14

```dax
'Retention Returned D8-14' =
			VAR SelectedDays = VALUES(Dim_Date[Date])
			VAR Candidates = FILTER(VALUES(Fact_Sessions[Customer_Key]), NOT ISBLANK(Fact_Sessions[Customer_Key]))
			VAR FirstDays = ADDCOLUMNS(Candidates, "@FirstDay",
			    CALCULATE(MINX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date)))
			VAR Cohort = FILTER(FirstDays, NOT ISBLANK([@FirstDay]) && [@FirstDay] IN SelectedDays)
			VAR LastObserved = CALCULATE(MAXX(Fact_Sessions, RELATED(Dim_Date[Date])), REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Customers), REMOVEFILTERS(Dim_Device), REMOVEFILTERS(Dim_Traffic), REMOVEFILTERS(Dim_Geography))
			VAR Eligible = FILTER(Cohort, [@FirstDay] + 14 <= LastObserved)
			VAR Returned = FILTER(Eligible,
			    VAR FirstDay = [@FirstDay]
			    RETURN CALCULATE(COUNTROWS(Fact_Sessions), FILTER(ALL(Dim_Date), Dim_Date[Date] >= FirstDay + 8 && Dim_Date[Date] <= FirstDay + 14)) > 0)
			RETURN IF(COUNTROWS(Eligible) > 0, COALESCE(COUNTROWS(Returned), 0))
```

### Retention Rate D8-14

```dax
'Retention Rate D8-14' = DIVIDE([Retention Returned D8-14], [Retention Eligible D8-14])
```
