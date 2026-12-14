# Report design and visual inventory

The report contains ten 1600 × 900 pages, nine visible and one hidden city detail page. Persian labels are preserved. The order below is the stored pageOrder, not a proposed narrative order. Visuals without field bindings (navigation, decoration, text) are counted but omitted from the binding table.

## 1. نگهداشت

Visibility: Visible; visual definitions: 27.

| Visual type | Query field bindings |
|---|---|
| lineChart | `Dim_Date.Date_FA`, `Fact_Sessions.Retention Rate D1-7`, `Fact_Sessions.Retention Rate D8-14` |
| card | `Fact_Sessions.Retention Rate D1-7` |
| card | `Fact_Sessions.Retention Cohort Users` |
| card | `Fact_Sessions.Returning User Rate` |
| tableEx | `Fact_Sessions.Retention Rate D8-14`, `Fact_Sessions.Retention Returned D8-14`, `Fact_Sessions.Retention Eligible D8-14`, `Fact_Sessions.Retention Rate D1-7`, `Fact_Sessions.Retention Returned D1-7`, `Fact_Sessions.Retention Eligible D1-7`, `Fact_Sessions.Retention Cohort Users`, `Sum(Dim_Date.Date_FA)` |
| card | `Fact_Sessions.Retention Rate D8-14` |
| slicer | `Dim_Date.Date` |

## 2. جغرافیا

Visibility: Visible; visual definitions: 24.

| Visual type | Query field bindings |
|---|---|
| slicer | `Dim_Geography.Country` |
| barChart | `Dim_Geography.Country_FA`, `Fact_Sessions.Session Conversion Rate`, `Fact_Sessions.Geo Conversion Gap`, `Fact_Sessions.Acquisition Revenue per Session`, `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Total Sessions` |
| tableEx | `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Geo Revenue Share`, `Fact_Sessions.Acquisition Recorded Revenue`, `Fact_Sessions.Geo Conversion Gap`, `Fact_Sessions.Session Conversion Rate`, `Fact_Sessions.Total Sessions`, `Dim_Geography.Country_FA` |
| slicer | `Dim_Traffic.Traffic_Medium_FA` |
| barChart | `Dim_Geography.Country_FA`, `Fact_Sessions.Total Sessions`, `Fact_Sessions.Session Conversion Rate`, `Fact_Sessions.Geo Conversion Gap`, `Fact_Sessions.Acquisition Revenue per Session`, `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Geo Conversion Opportunity Sessions` |
| slicer | `Dim_Date.Date` |
| barChart | `Dim_Geography.Country_FA`, `Fact_Sessions.Total Sessions`, `Fact_Sessions.Session Conversion Rate`, `Fact_Sessions.Geo Conversion Gap`, `Fact_Sessions.Acquisition Revenue per Session`, `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Geo Revenue Efficiency Index` |

## 3. دستگاه‌ها

Visibility: Visible; visual definitions: 20.

| Visual type | Query field bindings |
|---|---|
| slicer | `Dim_Date.Date` |
| clusteredBarChart | `Dim_Device.Device_Category_FA`, `Fact_Sessions.Device Session Share`, `Fact_Sessions.Sessions with Purchase`, `Fact_Sessions.Device Conversion Gap`, `Fact_Sessions.Device Recorded Revenue per Session`, `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Total Sessions` |
| clusteredBarChart | `Dim_Device.Device_Category_FA`, `Fact_Sessions.Device Session Share`, `Fact_Sessions.Sessions with Purchase`, `Fact_Sessions.Device Conversion Gap`, `Fact_Sessions.Device Recorded Revenue per Session`, `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Session Conversion Rate` |
| columnChart | `Dim_Device.Device_Category_FA`, `Dim_Device.Operating_System_FA`, `Fact_Sessions.Session Conversion Rate`, `Fact_Sessions.Checkout to Purchase Rate`, `Fact_Sessions.Device Recorded Revenue per Session`, `Fact_Sessions.Total Sessions` |

## 4. کانال جذب

Visibility: Visible; visual definitions: 21.

| Visual type | Query field bindings |
|---|---|
| slicer | `Dim_Date.Date` |
| tableEx | `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Acquisition Revenue Share Gap`, `Fact_Sessions.Acquisition Revenue per Session`, `Fact_Sessions.Acquisition Recorded Revenue`, `Fact_Sessions.Acquisition Conversion Gap`, `Fact_Sessions.Session Conversion Rate`, `Fact_Sessions.Acquisition Session Share`, `Fact_Sessions.Total Sessions`, `Dim_Traffic.Traffic_Medium_FA` |
| barChart | `Dim_Traffic.Traffic_Medium_FA`, `Fact_Sessions.Acquisition Recorded Revenue`, `Fact_Sessions.Acquisition Session Share`, `Fact_Sessions.Acquisition Revenue Share`, `Fact_Sessions.Acquisition Revenue per Session`, `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Session Conversion Rate` |
| barChart | `Dim_Traffic.Traffic_Medium_FA`, `Fact_Sessions.Acquisition Recorded Revenue`, `Fact_Sessions.Acquisition Session Share`, `Fact_Sessions.Acquisition Revenue Share`, `Fact_Sessions.Acquisition Revenue per Session`, `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Acquisition Revenue Share Gap` |
| slicer | `Dim_Traffic.Traffic_Source` |

## 5. بخش‌بندی

Visibility: Visible; visual definitions: 33.

| Visual type | Query field bindings |
|---|---|
| card | `Dim_Customers.Average Recency` |
| clusteredBarChart | `Dim_Customers.Customer_Segment_FA`, `Dim_Customers.RFM Customers`, `Dim_Customers.RFM Total Revenue`, `Dim_Customers.Average Monetary`, `Dim_Customers.RFM Customer Share`, `Dim_Customers.RFM Revenue Share` |
| card | `Dim_Customers.Average Monetary` |
| card | `Dim_Customers.Average Frequency` |
| slicer | `Dim_Date.Date` |
| card | `Dim_Customers.RFM Customers` |
| clusteredBarChart | `Dim_Customers.Customer_Segment_FA`, `Dim_Customers.RFM Customer Share`, `Dim_Customers.Average Monetary`, `Dim_Customers.RFM Total Revenue`, `Dim_Customers.Average Recency`, `Dim_Customers.RFM Customers` |
| slicer | `Dim_Customers.Customer_Segment_FA` |

Page filter/binding definition:
```json
{
  "filterConfig": {
    "filters": [
      {
        "name": "6c9f84e11cc8ce71a4ac",
        "field": {
          "Column": {
            "Expression": {
              "SourceRef": {
                "Entity": "Dim_Customers"
              }
            },
            "Property": "Customer Status"
          }
        },
        "type": "Categorical",
        "filter": {
          "Version": 2,
          "From": [
            {
              "Name": "d",
              "Entity": "Dim_Customers",
              "Type": 0
            }
          ],
          "Where": [
            {
              "Condition": {
                "In": {
                  "Expressions": [
                    {
                      "Column": {
                        "Expression": {
                          "SourceRef": {
                            "Source": "d"
                          }
                        },
                        "Property": "Customer Status"
                      }
                    }
                  ],
                  "Values": [
                    [
                      {
                        "Literal": {
                          "Value": "'RFM Eligible'"
                        }
                      }
                    ]
                  ]
                }
              }
            }
          ]
        },
        "howCreated": "User"
      }
    ]
  }
}
```

## 6. درآمد و فروش

Visibility: Visible; visual definitions: 32.

| Visual type | Query field bindings |
|---|---|
| slicer | `Dim_Device.Device_Category` |
| slicer | `Dim_Traffic.Traffic_Medium` |
| clusteredBarChart | `Dim_Traffic.Traffic_Medium_FA`, `Fact_Sessions.Total Sessions`, `Fact_Sessions.Session Conversion Rate`, `Fact_Events.Total Revenue`, `Fact_Events.Revenue per Session` |
| card | `Fact_Events.ARPPU` |
| slicer | `Dim_Date.Date` |
| areaChart | `Dim_Date.Date_FA`, `Fact_Events.Total Revenue`, `Fact_Events.Cumulative Revenue` |
| slicer | `Dim_Geography.Country` |
| card | `Fact_Events.ARPU` |
| clusteredBarChart | `Dim_Traffic.Traffic_Medium_FA`, `Fact_Sessions.Total Sessions`, `Fact_Sessions.Session Conversion Rate`, `Fact_Events.Revenue per Session`, `Fact_Events.Total Revenue` |

## 7. تعامل کاربران

Visibility: Visible; visual definitions: 28.

| Visual type | Query field bindings |
|---|---|
| slicer | `Dim_Geography.Country` |
| columnChart | `Fact_Sessions.Session Duration Group`, `Fact_Sessions.Average Session Duration`, `Fact_Sessions.Median Session Duration`, `Fact_Sessions.Total Sessions` |
| clusteredColumnChart | `Fact_Sessions.Session Purchase Status`, `Fact_Sessions.Total Sessions`, `Fact_Sessions.Median Session Duration`, `Fact_Sessions.Average Session Duration` |
| slicer | `Dim_Traffic.Traffic_Medium` |
| slicer | `Dim_Device.Device_Category` |
| slicer | `Dim_Date.Date` |
| scatterChart | `Dim_Device.Device_ID`, `Dim_Device.Device_Category_FA`, `Fact_Sessions.Total Sessions`, `Min(Dim_Device.Operating_System)`, `Fact_Sessions.Average Session Duration`, `Fact_Sessions.Events per Session` |

## 8. مسیر خرید

Visibility: Visible; visual definitions: 35.

| Visual type | Query field bindings |
|---|---|
| slicer | `Dim_Geography.Country` |
| slicer | `Dim_Device.Device_Category` |
| funnel | `Funnel_Stages.Stage`, `Fact_Sessions.Funnel Sessions` |
| donutChart | `Fact_Sessions.Cart and Checkout Sessions`, `Fact_Sessions.Checkout Without Cart` |
| card | `Fact_Sessions.View to Cart Drop-off Rate` |
| card | `Fact_Sessions.Checkout to Purchase Drop-off Rate` |
| card | `Fact_Sessions.Session to View Drop-off Rate` |
| slicer | `Dim_Traffic.Traffic_Medium` |
| slicer | `Dim_Date.Date` |
| card | `Fact_Sessions.Cart to Checkout Drop-off Rate` |

## 9. نمای کلی

Visibility: Visible; visual definitions: 35.

| Visual type | Query field bindings |
|---|---|
| clusteredColumnChart | `Dim_Date.Date_FA`, `Fact_Sessions.Total Sessions` |
| slicer | `Dim_Geography.Country` |
| card | `Fact_Events.Total Revenue` |
| slicer | `Dim_Traffic.Traffic_Medium` |
| card | `Fact_Sessions.Total Sessions` |
| card | `Fact_Sessions.Session Conversion Rate` |
| areaChart | `Dim_Date.Date_FA`, `Fact_Events.Total Revenue` |
| slicer | `Dim_Date.Date` |
| card | `Fact_Sessions.Total Users` |
| slicer | `Dim_Device.Device_Category` |

## 10. جزئیات شهرها

Visibility: HiddenInViewMode; visual definitions: 18.

| Visual type | Query field bindings |
|---|---|
| tableEx | `Fact_Sessions.Acquisition Revenue Coverage`, `Fact_Sessions.Acquisition Revenue per Session`, `Fact_Sessions.Geo Revenue Share`, `Fact_Sessions.Acquisition Recorded Revenue`, `Fact_Sessions.Geo Conversion Gap`, `Fact_Sessions.Session Conversion Rate`, `Fact_Sessions.Total Sessions`, `Dim_Geography.City_FA`, `Dim_Geography.Country_FA` |

Page filter/binding definition:
```json
{
  "filterConfig": {
    "filters": [
      {
        "name": "Filteref4c48a37ce74bcf9425",
        "field": {
          "Column": {
            "Expression": {
              "SourceRef": {
                "Entity": "Dim_Geography"
              }
            },
            "Property": "Country_FA"
          }
        },
        "type": "Categorical",
        "filter": {
          "Version": 2,
          "From": [
            {
              "Name": "d",
              "Entity": "Dim_Geography",
              "Type": 0
            }
          ],
          "Where": [
            {
              "Condition": {
                "In": {
                  "Expressions": [
                    {
                      "Column": {
                        "Expression": {
                          "SourceRef": {
                            "Source": "d"
                          }
                        },
                        "Property": "Country_FA"
                      }
                    }
                  ],
                  "Values": [
                    [
                      {
                        "Literal": {
                          "Value": "'ایالات متحده'"
                        }
                      }
                    ]
                  ]
                }
              }
            }
          ]
        },
        "howCreated": "Drillthrough",
        "objects": {
          "general": [
            {
              "properties": {
                "requireSingleSelect": {
                  "expr": {
                    "Literal": {
                      "Value": "true"
                    }
                  }
                }
              }
            }
          ]
        }
      }
    ]
  },
  "pageBinding": {
    "name": "Pod4adbdef3ca124ae99ff1",
    "type": "Drillthrough",
    "parameters": [
      {
        "name": "Param_Filteref4c48a37ce74bcf9425",
        "boundFilter": "Filteref4c48a37ce74bcf9425",
        "fieldExpr": {
          "Column": {
            "Expression": {
              "SourceRef": {
                "Entity": "Dim_Geography"
              }
            },
            "Property": "Country_FA"
          }
        }
      }
    ]
  }
}
```

## Navigation

10 bookmark definitions are present. The PBIP project successfully opened and refreshed in Power BI Desktop in the author's local environment. Systematic runtime validation of all report pages, visual rendering, navigation, bookmarks, interactions, drill-through and accessibility has not yet been completed.