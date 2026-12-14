# Data dictionary

Types below are semantic model types where declared. Calculated-column formulas are reproduced from TMDL; inferred types are not invented. Source files are UTF-8 comma-delimited CSVs. The seven CSVs were inspected; row-key uniqueness and dimension referential integrity are validated in [data_validation.md](data_validation.md).

## Dim_Customers

| Field | Model type | Meaning |
|---|---|---|
| `Customer_Key` | int64 | Customer relationship key |
| `Customer_ID` | double | Source customer identifier (stored as double; verify precision) |
| `First_Seen` | dateTime | First observed timestamp from source |
| `Last_Seen` | dateTime | Last observed timestamp from source |
| `Most_Observed_Country` | string | Source-provided most observed country; derivation unavailable |

### Calculated columns

#### Recency

```dax
Recency =
			
			VAR LastPurchaseID =
			    CALCULATE(
			        MAX(Fact_Events[Date_ID]),
			        Fact_Events[Event_Name] = "purchase"
			    )
			RETURN
			    IF(
			        ISBLANK(LastPurchaseID),
			        BLANK(),
			        DATEDIFF(
			            DATE(
			                INT(LastPurchaseID / 10000),
			                MOD(INT(LastPurchaseID / 100), 100),
			                MOD(LastPurchaseID, 100)
			            ),
			            DATE(2020, 12, 1),
			            DAY
			        )
			    )
```

#### Frequency

```dax
Frequency =
			
			COALESCE(
			    CALCULATE(
			        COUNTROWS(Fact_Sessions),
			        Fact_Sessions[Has_purchase] = 1
			    ),
			    0
			)
```

#### Monetary

```dax
Monetary =
			
			CALCULATE(
			    SUM(Fact_Events[Purchase_Revenue]),
			    Fact_Events[Event_Name] = "purchase"
			)
```

#### Customer Status

```dax
'Customer Status' =
			
			SWITCH(
			    TRUE(),
			    Dim_Customers[Frequency] = 0,
			        "Non-Purchasing User",
			    ISBLANK(Dim_Customers[Monetary]),
			        "Missing Revenue",
			    "RFM Eligible"
			)
```

#### R_Score

```dax
R_Score =
			
			IF(
			    Dim_Customers[Customer Status] <> "RFM Eligible",
			    BLANK(),
			    SWITCH(
			        TRUE(),
			        Dim_Customers[Recency] <= 6, 5,
			        Dim_Customers[Recency] <= 12, 4,
			        Dim_Customers[Recency] <= 18, 3,
			        Dim_Customers[Recency] <= 24, 2,
			        1
			    )
			)
```

#### F_Score

```dax
F_Score =
			
			IF(
			    Dim_Customers[Customer Status] <> "RFM Eligible",
			    BLANK(),
			    MIN(Dim_Customers[Frequency], 5)
			)
```

#### M_Score

```dax
M_Score =
			
			VAR EligibleCustomers =
			    FILTER(
			        ALL(
			            Dim_Customers[Monetary],
			            Dim_Customers[Customer Status]
			        ),
			        Dim_Customers[Customer Status] = "RFM Eligible"
			    )
			VAR P20 =
			    PERCENTILEX.INC(
			        FILTER(
			            ALL(Dim_Customers),
			            Dim_Customers[Customer Status] = "RFM Eligible"
			        ),
			        Dim_Customers[Monetary],
			        0.2
			    )
			VAR P40 =
			    PERCENTILEX.INC(
			        FILTER(
			            ALL(Dim_Customers),
			            Dim_Customers[Customer Status] = "RFM Eligible"
			        ),
			        Dim_Customers[Monetary],
			        0.4
			    )
			VAR P60 =
			    PERCENTILEX.INC(
			        FILTER(
			            ALL(Dim_Customers),
			            Dim_Customers[Customer Status] = "RFM Eligible"
			        ),
			        Dim_Customers[Monetary],
			        0.6
			    )
			VAR P80 =
			    PERCENTILEX.INC(
			        FILTER(
			            ALL(Dim_Customers),
			            Dim_Customers[Customer Status] = "RFM Eligible"
			        ),
			        Dim_Customers[Monetary],
			        0.8
			    )
			RETURN
			    IF(
			        Dim_Customers[Customer Status] <> "RFM Eligible",
			        BLANK(),
			        SWITCH(
			            TRUE(),
			            Dim_Customers[Monetary] <= P20, 1,
			            Dim_Customers[Monetary] <= P40, 2,
			            Dim_Customers[Monetary] <= P60, 3,
			            Dim_Customers[Monetary] <= P80, 4,
			            5
			        )
			    )
```

#### RFM_Score

```dax
RFM_Score =
			
			IF(
			    Dim_Customers[Customer Status] = "RFM Eligible",
			    Dim_Customers[R_Score] * 100 +
			    Dim_Customers[F_Score] * 10 +
			    Dim_Customers[M_Score],
			    BLANK()
			)
```

#### Customer Segment

```dax
'Customer Segment' =
			
			SWITCH(
			    TRUE(),
			
			    Dim_Customers[Customer Status] = "Non-Purchasing User",
			        "Non-Purchasing Users",
			
			    Dim_Customers[Customer Status] = "Missing Revenue",
			        "Missing Revenue",
			
			    Dim_Customers[R_Score] >= 4 &&
			    Dim_Customers[F_Score] >= 2 &&
			    Dim_Customers[M_Score] >= 4,
			        "Champions",
			
			    Dim_Customers[F_Score] >= 2,
			        "Repeat Customers",
			
			    Dim_Customers[M_Score] >= 4,
			        "High Value Customers",
			
			    Dim_Customers[R_Score] >= 4,
			        "Recent Customers",
			
			    Dim_Customers[R_Score] <= 2,
			        "Reactivation Candidates",
			
			    "Regular Customers"
			)
```

#### Customer_Segment_FA

```dax
Customer_Segment_FA =
			
			SWITCH(
			    Dim_Customers[Customer Segment],
			    "High Value Customers", "مشتریان ارزشمند",
			    "Recent Customers", "خریداران اخیر",
			    "Reactivation Candidates", "مستعد فعال‌سازی مجدد",
			    "Regular Customers", "مشتریان عادی",
			    "Repeat Customers", "خریداران تکراری",
			    "Champions", "مشتریان ممتاز",
			    "Non-Purchasing Users", "کاربران بدون خرید",
			    "Missing Revenue", "فاقد اطلاعات درآمدی",
			    "نامشخص"
			)
```

## Dim_Date

| Field | Model type | Meaning |
|---|---|---|
| `Date` | dateTime | Calendar date |
| `Date_ID` | int64 | Date relationship key; RFM assumes YYYYMMDD |
| `Year` | int64 | Calendar year |
| `Quarter` | int64 | Calendar quarter |
| `Month` | int64 | Month number |
| `Month_Name` | string | Month label |
| `Day` | int64 | Day of month |
| `Day_Name` | string | Weekday label |
| `Week` | int64 | Week number; convention unverified |
| `Day_Of_Week` | int64 | Weekday number; convention unverified |
| `Is_Weekend` | boolean | Source weekend indicator |

### Calculated columns

#### Date_FA

```dax
Date_FA =
			
			DAY(Dim_Date[Date])
```

#### Cohort_Date_Label

```dax
Cohort_Date_Label = FORMAT(Dim_Date[Date], "yyyy-MM-dd")
```

## Dim_Device

| Field | Model type | Meaning |
|---|---|---|
| `Device_ID` | int64 | Device relationship key |
| `Device_Category` | string | Device category |
| `Operating_System` | string | Operating system |

### Calculated columns

#### Device_Category_FA

```dax
Device_Category_FA =
			
			SWITCH(
			    Dim_Device[Device_Category],
			    "desktop", "رایانه",
			    "mobile", "موبایل",
			    "tablet", "تبلت",
			    "نامشخص"
			)
```

#### Operating_System_FA

```dax
Operating_System_FA =
			
			SWITCH(
			    Dim_Device[Operating_System],
			    "Android", "اندروید",
			    "iOS", "iOS",
			    "Macintosh", "مکینتاش",
			    "Web", "وب",
			    "Windows", "ویندوز",
			    "<Other>", "سایر",
			    Dim_Device[Operating_System]
			)
```

## Dim_Geography

| Field | Model type | Meaning |
|---|---|---|
| `Geography_ID` | int64 | Geographic relationship key |
| `Country` | string | Country label |
| `City` | string | City label |

### Calculated columns

#### Country_FA

```dax
Country_FA = 
			
			VAR CountryName =
			    TRIM(
			        SUBSTITUTE(
			            Dim_Geography[Country],
			            UNICHAR(160),
			            " "
			        )
			    )
			RETURN
			    SWITCH(
			        CountryName,
			        "(not set)", "نامشخص",
			        "Albania", "آلبانی",
			        "Algeria", "الجزایر",
			        "Argentina", "آرژانتین",
			        "Armenia", "ارمنستان",
			        "Australia", "استرالیا",
			        "Austria", "اتریش",
			        "Azerbaijan", "آذربایجان",
			        "Bahamas", "باهاما",
			        "Bahrain", "بحرین",
			        "Bangladesh", "بنگلادش",
			        "Belarus", "بلاروس",
			        "Belgium", "بلژیک",
			        "Bolivia", "بولیوی",
			        "Bosnia & Herzegovina", "بوسنی و هرزگوین",
			        "Brazil", "برزیل",
			        "Bulgaria", "بلغارستان",
			        "Cambodia", "کامبوج",
			        "Canada", "کانادا",
			        "Chile", "شیلی",
			        "China", "چین",
			        "Colombia", "کلمبیا",
			        "Costa Rica", "کاستاریکا",
			        "Croatia", "کرواسی",
			        "Cyprus", "قبرس",
			        "Czechia", "جمهوری چک",
			        "Denmark", "دانمارک",
			        "Dominican Republic", "جمهوری دومینیکن",
			        "Ecuador", "اکوادور",
			        "Egypt", "مصر",
			        "El Salvador", "السالوادور",
			        "Estonia", "استونی",
			        "Finland", "فنلاند",
			        "France", "فرانسه",
			        "Georgia", "گرجستان",
			        "Germany", "آلمان",
			        "Ghana", "غنا",
			        "Greece", "یونان",
			        "Guatemala", "گواتمالا",
			        "Honduras", "هندوراس",
			        "Hong Kong", "هنگ‌کنگ",
			        "Hungary", "مجارستان",
			        "Iceland", "ایسلند",
			        "India", "هند",
			        "Indonesia", "اندونزی",
			        "Iraq", "عراق",
			        "Ireland", "ایرلند",
			        "Israel", "اسرائیل",
			        "Italy", "ایتالیا",
			        "Jamaica", "جامائیکا",
			        "Japan", "ژاپن",
			        "Jordan", "اردن",
			        "Kazakhstan", "قزاقستان",
			        "Kenya", "کنیا",
			        "Kosovo", "کوزوو",
			        "Kuwait", "کویت",
			        "Latvia", "لتونی",
			        "Lebanon", "لبنان",
			        "Lithuania", "لیتوانی",
			        "Luxembourg", "لوکزامبورگ",
			        "Macao", "ماکائو",
			        "Malaysia", "مالزی",
			        "Malta", "مالت",
			        "Mexico", "مکزیک",
			        "Mongolia", "مغولستان",
			        "Morocco", "مراکش",
			        "Myanmar (Burma)", "میانمار",
			        "Nepal", "نپال",
			        "Netherlands", "هلند",
			        "New Zealand", "نیوزیلند",
			        "Nigeria", "نیجریه",
			        "North Macedonia", "مقدونیه شمالی",
			        "Norway", "نروژ",
			        "Oman", "عمان",
			        "Pakistan", "پاکستان",
			        "Palestine", "فلسطین",
			        "Panama", "پاناما",
			        "Paraguay", "پاراگوئه",
			        "Peru", "پرو",
			        "Philippines", "فیلیپین",
			        "Poland", "لهستان",
			        "Portugal", "پرتغال",
			        "Puerto Rico", "پورتوریکو",
			        "Qatar", "قطر",
			        "Romania", "رومانی",
			        "Russia", "روسیه",
			        "Saudi Arabia", "عربستان سعودی",
			        "Serbia", "صربستان",
			        "Singapore", "سنگاپور",
			        "Slovakia", "اسلواکی",
			        "Slovenia", "اسلوونی",
			        "South Africa", "آفریقای جنوبی",
			        "South Korea", "کره جنوبی",
			        "Spain", "اسپانیا",
			        "Sri Lanka", "سری‌لانکا",
			        "Sweden", "سوئد",
			        "Switzerland", "سوئیس",
			        "Taiwan", "تایوان",
			        "Thailand", "تایلند",
			        "Trinidad & Tobago", "ترینیداد و توباگو",
			        "Tunisia", "تونس",
			        "Turkey", "ترکیه",
			        "Ukraine", "اوکراین",
			        "United Arab Emirates", "امارات متحده عربی",
			        "United Kingdom", "بریتانیا",
			        "United States", "ایالات متحده",
			        "Uruguay", "اروگوئه",
			        "Venezuela", "ونزوئلا",
			        "Vietnam", "ویتنام",
			        "", "نامشخص",
			        BLANK(), "نامشخص",
			        CountryName
			    )
```

#### City_FA

```dax
City_FA =
			
			VAR CityName =
			    TRIM ( SUBSTITUTE ( Dim_Geography[City], UNICHAR(160), " " ) )
			RETURN
			    SWITCH (
			        CityName,
			        "", "نامشخص",
			        "(not set)", "نامشخص",
			        "Aarhus", "آرهوس",
			        "Abbotsford", "ابوتسفورد",
			        "Abu Dhabi", "ابوظبی",
			        "Accra", "آکرا",
			        "Adana", "آدانا",
			        "Adelaide", "آدلاید",
			        "Agra", "آگرا",
			        "Ahmedabad", "احمدآباد",
			        "Ajax", "آژاکس",
			        "Alameda", "آلامدا",
			        "Albany", "آلبانی",
			        "Albuquerque", "آلبوکرکی",
			        "Alexandria", "الکساندریا",
			        "Alicante", "آلیکانته",
			        "Aligarh", "علیگر",
			        "Almaty", "آلماتی",
			        "Almere", "آلمیره",
			        "Amsterdam", "آمستردام",
			        "Anaheim", "آناهایم",
			        "Ankara", "آنکارا",
			        "Ann Arbor", "ان آربر",
			        "Antalya", "آنتالیا",
			        "Antwerp", "آنتورپ",
			        "Arlington", "آرلینگتون",
			        "Arlington Heights", "آرلینگتون هایتس",
			        "Ashburn", "اشبرن",
			        "Asheville", "اشویل",
			        "Athens", "آتن",
			        "Atlanta", "آتلانتا",
			        "Auburn", "آبرن",
			        "Auckland", "آوکلند",
			        "Aurora", "آرورا",
			        "Austin", "آستین",
			        "Bakersfield", "بیکرزفیلد",
			        "Baku", "باکو",
			        "Baltimore", "بالتیمور",
			        "Bandung", "باندونگ",
			        "Bangkok", "بانکوک",
			        "Barcelona", "بارسلونا",
			        "Bardhaman", "بردهمان",
			        "Bari", "باری",
			        "Barrie", "بری",
			        "Batam", "باتام",
			        "Baton Rouge", "باتون روژ",
			        "Beaverton", "بیورتون",
			        "Beijing", "پکن",
			        "Beirut", "بیروت",
			        "Bekasi", "بکاسی",
			        "Belgrade", "بلگراد",
			        "Bellevue", "بلویو",
			        "Belo Horizonte", "بلو هوریزونته",
			        "Bengaluru", "بنگلور",
			        "Berkeley", "برکلی",
			        "Berlin", "برلین",
			        "Bern", "برن",
			        "Bethesda", "بتزدا",
			        "Bhopal", "بوپال",
			        "Bhubaneswar", "بوبانسوار",
			        "Bilbao", "بیلبائو",
			        "Birmingham", "بیرمنگام",
			        "Blackhawk", "بلک هاوک",
			        "Boardman", "بوردمن",
			        "Boca Raton", "بوکا راتون",
			        "Bogota", "بوگوتا",
			        "Boise", "بویزی",
			        "Bologna", "بولونیا",
			        "Bordeaux", "بوردو",
			        "Boston", "بوستون",
			        "Boulder", "بولدر",
			        "Brampton", "برمپتون",
			        "Brantford", "برنتفورد",
			        "Brasilia", "برازیلیا",
			        "Bratislava", "براتیسلاوا",
			        "Breda", "بردا",
			        "Brentwood", "برنتوود",
			        "Brescia", "برشا",
			        "Brisbane", "بریزبن",
			        "Bristol", "بریستول",
			        "Broken Arrow", "بروکن ارو",
			        "Brussels", "بروکسل",
			        "Bucharest", "بخارست",
			        "Budapest", "بوداپست",
			        "Buenos Aires", "بوئنوس آیرس",
			        "Buffalo", "بوفالو",
			        "Burlingame", "برلینگیم",
			        "Burlington", "برلینگتون",
			        "Burnaby", "برنابی",
			        "Bursa", "بورسا",
			        "Busan", "بوسان",
			        "Cairo", "قاهره",
			        "Calgary", "کلگری",
			        "Cali", "کالی",
			        "Cambridge", "کمبریج",
			        "Campbell", "کمبل",
			        "Canberra", "کانبرا",
			        "Cape Town", "کیپ تاون",
			        "Cardiff", "کاردیف",
			        "Cary", "کری",
			        "Casablanca", "کازابلانکا",
			        "Cebu City", "سبو سیتی",
			        "Cedar Rapids", "سیدر رپیدز",
			        "Champaign", "شمپین",
			        "Chandigarh", "چندیگر",
			        "Chandler", "چندلر",
			        "Chantilly", "شانتیلی",
			        "Charleston", "چارلستون",
			        "Charlotte", "شارلوت",
			        "Charlottesville", "شارلوتزویل",
			        "Chatham-Kent", "چتم کنت",
			        "Chattanooga", "چاتانوگا",
			        "Chengdu", "چنگدو",
			        "Chennai", "چنای",
			        "Cheonan-si", "چئونان",
			        "Cherry Hill", "چری هیل",
			        "Chesapeake", "چساپیک",
			        "Cheyenne", "شاین",
			        "Chicago", "شیکاگو",
			        "Chiyoda City", "چیودا",
			        "Chula Vista", "چولا ویستا",
			        "Chuo City", "چوئو",
			        "Cincinnati", "سینسیناتی",
			        "Ciudad Juarez", "سیوداد خوارز",
			        "Clarksville", "کلارکسویل",
			        "Clermont", "کلرمونت",
			        "Cleveland", "کلیولند",
			        "Clifton", "کلیفتون",
			        "Cluj-Napoca", "کلوژ ناپوکا",
			        "Coffeyville", "کافیویل",
			        "Coimbatore", "کویمباتور",
			        "College Station", "کالج استیشن",
			        "Cologne", "کلن",
			        "Colombo", "کلمبو",
			        "Colorado Springs", "کلرادو اسپرینگز",
			        "Columbia", "کلمبیا",
			        "Columbus", "کلمبوس",
			        "Concord", "کنکورد",
			        "Copenhagen", "کپنهاگ",
			        "Coquitlam", "کوکیتلام",
			        "Cork", "کورک",
			        "Corpus Christi", "کورپوس کریستی",
			        "Costa Mesa", "کوستا مسا",
			        "Coventry", "کاونتری",
			        "Croydon", "کرویدون",
			        "Cumming", "کامینگ",
			        "Cupertino", "کوپرتینو",
			        "Curitiba", "کوریتیبا",
			        "Cypress", "سایپرس",
			        "Daegu", "دئگو",
			        "Daejeon", "دائجون",
			        "Dallas", "دالاس",
			        "Daly City", "دیلی سیتی",
			        "Dammam", "دمام",
			        "Danville", "دنویل",
			        "Dartmouth", "دارتموث",
			        "Dehradun", "دهرادون",
			        "Delhi", "دهلی",
			        "Denver", "دنور",
			        "Depok", "دپوک",
			        "Des Moines", "دی موین",
			        "Detroit", "دیترویت",
			        "Dhaka", "داکا",
			        "Dnipro", "دنیپرو",
			        "Doha", "دوحه",
			        "Dongguan", "دونگوان",
			        "Dubai", "دبی",
			        "Dublin", "دوبلین",
			        "Durham", "دورهام",
			        "Dusseldorf", "دوسلدورف",
			        "Eau Claire", "او کلر",
			        "Edinburgh", "ادینبرو",
			        "Edison", "ادیسون",
			        "Edmonton", "ادمونتون",
			        "Eindhoven", "آیندهوون",
			        "El Paso", "ال پاسو",
			        "Elgin", "الجین",
			        "Elk Grove", "الک گروو",
			        "Eugene", "یوجین",
			        "Evanston", "اوانستون",
			        "Everett", "اورت",
			        "Fairfield", "فرفیلد",
			        "Faridabad", "فریدآباد",
			        "Farmington Hills", "فارمینگتون هیلز",
			        "Florence", "فلورانس",
			        "Fontana", "فونتانا",
			        "Fort Lauderdale", "فورت لادردیل",
			        "Fort Wayne", "فورت وین",
			        "Fort Worth", "فورت ورث",
			        "Foster City", "فاستر سیتی",
			        "Frankfurt", "فرانکفورت",
			        "Franklin", "فرانکلین",
			        "Fredericton", "فردریکتون",
			        "Fremont", "فریمونت",
			        "Fresno", "فرزنو",
			        "Frisco", "فریسکو",
			        "Fukuoka", "فوکوئوکا",
			        "Gainesville", "گینزویل",
			        "Gatineau", "گاتینو",
			        "Gdansk", "گدانسک",
			        "Geneva", "ژنو",
			        "Germantown", "جرمن تاون",
			        "Ghaziabad", "غازی آباد",
			        "Ghent", "خنت",
			        "Gilbert", "گیلبرت",
			        "Glasgow", "گلاسگو",
			        "Glendale", "گلندیل",
			        "Goose Creek", "گوس کریک",
			        "Gothenburg", "گوتنبرگ",
			        "Gowanda", "گواندا",
			        "Goyang-si", "گویانگ",
			        "Granada", "گرانادا",
			        "Granby", "گرانبی",
			        "Grand Rapids", "گرند رپیدز",
			        "Greater Sudbury", "گریتر سادبری",
			        "Greensboro", "گرینزبورو",
			        "Guadalajara", "گوادالاخارا",
			        "Guangzhou", "گوانگژو",
			        "Guatemala City", "گواتمالاسیتی",
			        "Guelph", "گوئلف",
			        "Guiyang", "گویانگ",
			        "Gurgaon", "گورگائون",
			        "Guwahati", "گواهاتی",
			        "Halifax", "هلیفکس",
			        "Hamburg", "هامبورگ",
			        "Hamilton", "همیلتون",
			        "Hangzhou", "هانگژو",
			        "Hanoi", "هانوی",
			        "Hanover", "هانوفر",
			        "Hartford", "هارتفورد",
			        "Hayward", "هیورد",
			        "Helsinki", "هلسینکی",
			        "Hialeah", "هایالیا",
			        "Ho Chi Minh City", "هوشی مین",
			        "Hollywood", "هالیوود",
			        "Honolulu", "هونولولو",
			        "Hoover", "هوور",
			        "Houston", "هیوستون",
			        "Huntsville", "هانتسویل",
			        "Hyderabad", "حیدرآباد",
			        "Imphal", "ایمفال",
			        "Incheon", "اینچئون",
			        "Indianapolis", "ایندیاناپولیس",
			        "Indore", "ایندور",
			        "Irvine", "ارواین",
			        "Irving", "اروینگ",
			        "Islamabad", "اسلام آباد",
			        "Istanbul", "استانبول",
			        "Izmir", "ازمیر",
			        "Jackson", "جکسون",
			        "Jacksonville", "جکسونویل",
			        "Jaipur", "جیپور",
			        "Jakarta", "جاکارتا",
			        "Jammu", "جامو",
			        "Jeddah", "جده",
			        "Jerez de la Frontera", "خرس د لا فرونترا",
			        "Jersey City", "جرزی سیتی",
			        "Jodhpur", "جودپور",
			        "Johannesburg", "ژوهانسبورگ",
			        "Johns Creek", "جانز کریک",
			        "Johor Bahru", "جوهور بهرو",
			        "Kalamazoo", "کالامازو",
			        "Kanpur", "کانپور",
			        "Kansas City", "کانزاس سیتی",
			        "Karachi", "کراچی",
			        "Kathmandu", "کاتماندو",
			        "Katowice", "کاتوویتسه",
			        "Kawasaki", "کاوازاکی",
			        "Kelowna", "کلونا",
			        "Kharkiv", "خارکیف",
			        "Kingston", "کینگستون",
			        "Kirkland", "کرکلند",
			        "Kitchener", "کیچنر",
			        "Knoxville", "ناکسویل",
			        "Kochi", "کوچی",
			        "Kolkata", "کلکته",
			        "Konya", "قونیه",
			        "Krakow", "کراکوف",
			        "Kuala Lumpur", "کوالالامپور",
			        "Kyiv", "کیف",
			        "Lagos", "لاگوس",
			        "Lahore", "لاهور",
			        "Lakewood", "لیک وود",
			        "Lancaster", "لنکستر",
			        "Langley Township", "لنگلی تاون شیپ",
			        "Laredo", "لاریدو",
			        "Las Vegas", "لاس وگاس",
			        "Lausanne", "لوزان",
			        "Laval", "لاوال",
			        "Lawrenceville", "لارنسویل",
			        "Leeds", "لیدز",
			        "Lethbridge", "لتبریج",
			        "Levis", "لوی",
			        "Lexington", "لکسینگتون",
			        "Lille", "لیل",
			        "Lincoln", "لینکلن",
			        "Lisbon", "لیسبون",
			        "Little Rock", "لیتل راک",
			        "Livermore", "لیورمور",
			        "Liverpool", "لیورپول",
			        "Livonia", "لیوونیا",
			        "Ljubljana", "لیوبلیانا",
			        "Lodz", "ووج",
			        "London", "لندن",
			        "Long Beach", "لانگ بیچ",
			        "Longtan District", "منطقه لونگتان",
			        "Longueuil", "لونگوی",
			        "Los Altos", "لس آلتوس",
			        "Los Angeles", "لس آنجلس",
			        "Los Gatos", "لس گاتوس",
			        "Louisville", "لوئیویل",
			        "Lubbock", "لاباک",
			        "Lucknow", "لکنو",
			        "Ludhiana", "لودیانا",
			        "Luxembourg", "لوکزامبورگ",
			        "Lviv", "لویو",
			        "Lyon", "لیون",
			        "Macau", "ماکائو",
			        "Madison", "مدیسون",
			        "Madrid", "مادرید",
			        "Makassar", "ماکاسار",
			        "Makati", "ماکاتی",
			        "Malaga", "مالاگا",
			        "Malden", "مالدن",
			        "Malmo", "مالمو",
			        "Manchester", "منچستر",
			        "Manila", "مانیل",
			        "Maple Ridge", "میپل ریج",
			        "Marietta", "مریتا",
			        "Markham", "مارکام",
			        "Marseille", "مارسی",
			        "McKinney", "مک کینی",
			        "McLean", "مک لین",
			        "Medan", "مدان",
			        "Medellin", "مدلین",
			        "Meerut", "میرت",
			        "Melbourne", "ملبورن",
			        "Memphis", "ممفیس",
			        "Menlo Park", "منلو پارک",
			        "Mesa", "مسا",
			        "Mesquite", "مسکیت",
			        "Metairie", "متری",
			        "Mexicali", "مکسیکالی",
			        "Mexico City", "مکزیکوسیتی",
			        "Meycauayan", "میکاوایان",
			        "Miami", "میامی",
			        "Milan", "میلان",
			        "Milpitas", "میلپیتاس",
			        "Milton", "میلتون",
			        "Milwaukee", "میلواکی",
			        "Minato City", "میناتو",
			        "Minneapolis", "مینیاپولیس",
			        "Minsk", "مینسک",
			        "Mira Bhayandar", "میرا بهایندر",
			        "Mission Viejo", "میشن ویخو",
			        "Mississauga", "میسیساگا",
			        "Mobile", "موبیل",
			        "Modesto", "مودستو",
			        "Moncton", "مانکتون",
			        "Monterrey", "مونتری",
			        "Montevideo", "مونته ویدئو",
			        "Montgomery", "مونتگمری",
			        "Montpellier", "مون پلیه",
			        "Montreal", "مونترآل",
			        "Monza", "مونتزا",
			        "Morgan Hill", "مورگان هیل",
			        "Moscow", "مسکو",
			        "Mountain View", "مانتین ویو",
			        "Mumbai", "بمبئی",
			        "Munich", "مونیخ",
			        "Murfreesboro", "مرفریزبورو",
			        "Mysuru", "میسور",
			        "Nagoya", "ناگویا",
			        "Nagpur", "ناگپور",
			        "Nairobi", "نایروبی",
			        "Nanaimo", "نانایمو",
			        "Nanjing", "نانجینگ",
			        "Nantes", "نانت",
			        "Naperville", "نیپرویل",
			        "Naples", "ناپل",
			        "Nashville", "نشویل",
			        "Nassau", "ناسائو",
			        "Navi Mumbai", "ناوی بمبئی",
			        "Neipu Township", "بخش نیپو",
			        "New Cairo City", "قاهره جدید",
			        "New Delhi", "دهلی نو",
			        "New Orleans", "نیواورلئان",
			        "New York", "نیویورک",
			        "Newark", "نیوآرک",
			        "Newcastle upon Tyne", "نیوکاسل آپون تاین",
			        "Newmarket", "نیومارکت",
			        "Noida", "نویدا",
			        "Norderstedt", "نوردرشتت",
			        "Norfolk", "نورفک",
			        "North Bergen", "نورث برگن",
			        "North Creek", "نورث کریک",
			        "North Vancouver", "ونکوور شمالی",
			        "Nottingham", "ناتینگهام",
			        "Nuremberg", "نورنبرگ",
			        "Oakland", "اوکلند",
			        "Oakville", "اوکویل",
			        "Odesa", "اودسا",
			        "Oklahoma City", "اکلاهما سیتی",
			        "Omaha", "اوماها",
			        "Ontario", "انتاریو",
			        "Orlando", "اورلاندو",
			        "Osaka", "اوساکا",
			        "Oshawa", "اوشاوا",
			        "Oslo Municipality", "اسلو",
			        "Ota City", "اوتا",
			        "Ottawa", "اتاوا",
			        "Pacifica", "پاسیفیکا",
			        "Palma", "پالما",
			        "Palo Alto", "پالو آلتو",
			        "Panama City", "پاناماسیتی",
			        "Panipat", "پانی پت",
			        "Paramus", "پاراموس",
			        "Paris", "پاریس",
			        "Parsons", "پارسونز",
			        "Pasadena", "پاسادینا",
			        "Patna", "پتنا",
			        "Perth", "پرت",
			        "Petah Tikva", "پتخ تیکوا",
			        "Petaling Jaya", "پتالینگ جایا",
			        "Pflugerville", "فلوگرویل",
			        "Philadelphia", "فیلادلفیا",
			        "Phnom Penh", "پنوم پن",
			        "Phoenix", "فینیکس",
			        "Pickering", "پیکرینگ",
			        "Pimpri-Chinchwad", "پیمپری چینچواد",
			        "Pittsburgh", "پیتسبورگ",
			        "Plano", "پلینو",
			        "Pleasanton", "پلزنتون",
			        "Port Coquitlam", "پورت کوکیتلام",
			        "Portland", "پورتلند",
			        "Porto", "پورتو",
			        "Porto Alegre", "پورتو آلگره",
			        "Poznan", "پوزنان",
			        "Pozuelo de Alarcon", "پوسوئلو د آلارکون",
			        "Prague", "پراگ",
			        "Providence", "پراویدنس",
			        "Puchong", "پوچونگ",
			        "Pune", "پونه",
			        "Qingdao", "چینگدائو",
			        "Quebec City", "شهر کبک",
			        "Quezon City", "کزون سیتی",
			        "Quincy", "کوینسی",
			        "Quito", "کیتو",
			        "Raipur", "رایپور",
			        "Rajkot", "راجکوت",
			        "Raleigh", "رالی",
			        "Ranchi", "رانچی",
			        "Rancho Cucamonga", "رانچو کوکامونگا",
			        "Rawalpindi", "راولپندی",
			        "Reading", "ردینگ",
			        "Redmond", "ردموند",
			        "Redondo Beach", "ردوندو بیچ",
			        "Redwood City", "ردوود سیتی",
			        "Regina", "رجاینا",
			        "Rennes", "رن",
			        "Reno", "رینو",
			        "Reston", "رستون",
			        "Reykjavik", "ریکیاویک",
			        "Richardson", "ریچاردسون",
			        "Richmond", "ریچموند",
			        "Richmond Hill", "ریچموند هیل",
			        "Riga", "ریگا",
			        "Rio de Janeiro", "ریو دو ژانیرو",
			        "Riverside", "ریورساید",
			        "Riyadh", "ریاض",
			        "Rochester", "راچستر",
			        "Rockford", "راکفورد",
			        "Rome", "رم",
			        "Roseville", "رزویل",
			        "Roslyn Heights", "رازلین هایتس",
			        "Rotterdam", "روتردام",
			        "Round Rock", "راوند راک",
			        "Sacramento", "ساکرامنتو",
			        "Saguenay", "ساگنه",
			        "Sahibzada Ajit Singh Nagar", "صاحبزاده اجیت سینگ نگر",
			        "Saint John", "سنت جان",
			        "Saint Paul", "سنت پل",
			        "Saint Petersburg", "سن پترزبورگ",
			        "Saint-Jean-sur-Richelieu", "سن ژان سور ریشلیو",
			        "Saint-Jerome", "سن ژروم",
			        "Salinas", "سالیناس",
			        "Salmon Arm", "سالمون آرم",
			        "Salt Lake City", "سالت لیک سیتی",
			        "Sammamish", "سامامیش",
			        "San Antonio", "سن آنتونیو",
			        "San Bruno", "سن برونو",
			        "San Carlos", "سن کارلوس",
			        "San Diego", "سن دیگو",
			        "San Francisco", "سان فرانسیسکو",
			        "San Jose", "سن خوزه",
			        "San Juan", "سان خوان",
			        "San Leandro", "سن لیاندرو",
			        "San Mateo", "سن ماتئو",
			        "San Rafael", "سن رافائل",
			        "San Ramon", "سن رامون",
			        "San Salvador", "سان سالوادور",
			        "Sandy Springs", "سندی اسپرینگز",
			        "Santa Ana", "سانتا آنا",
			        "Santa Clara", "سانتا کلارا",
			        "Santa Clarita", "سانتا کلاریتا",
			        "Santa Cruz", "سانتا کروز",
			        "Santa Monica", "سانتا مونیکا",
			        "Santiago", "سانتیاگو",
			        "Santiago de Queretaro", "سانتیاگو د کرتارو",
			        "Santo Domingo", "سانتو دومینگو",
			        "Sao Paulo", "سائو پائولو",
			        "Saratoga", "ساراتوگا",
			        "Saskatoon", "ساسکاتون",
			        "Schaumburg", "شامبورگ",
			        "Scottsdale", "اسکاتسدیل",
			        "Seattle", "سیاتل",
			        "Secaucus", "سیکاکوس",
			        "Secunderabad", "سکندرآباد",
			        "Semarang", "سمارانگ",
			        "Seongnam-si", "سونگنام",
			        "Seoul", "سئول",
			        "Setagaya City", "ستاگایا",
			        "Seville", "سویا",
			        "Shah Alam", "شاه عالم",
			        "Shanghai", "شانگهای",
			        "Sharjah", "شارجه",
			        "Sheffield", "شفیلد",
			        "Shenzhen", "شنژن",
			        "Sherbrooke", "شربروک",
			        "Sherwood Park", "شروود پارک",
			        "Shibuya City", "شیبویا",
			        "Shimla", "شیملا",
			        "Shinagawa City", "شیناگاوا",
			        "Shinjuku City", "شینجوکو",
			        "Sialkot", "سیالکوت",
			        "Siliguri", "سیلیگوری",
			        "Singapore", "سنگاپور",
			        "Sioux Falls", "سو فالز",
			        "Slough", "اسلاو",
			        "Smyrna", "اسمیرنا",
			        "Sofia", "صوفیه",
			        "Somerville", "سامرویل",
			        "South San Francisco", "سان فرانسیسکوی جنوبی",
			        "South Tangerang", "تانگرانگ جنوبی",
			        "Spokane", "اسپوکن",
			        "Springfield", "اسپرینگفیلد",
			        "St. Catharines", "سنت کاترینز",
			        "St. John's", "سنت جانز",
			        "St. Louis", "سنت لوئیس",
			        "St. Petersburg", "سنت پترزبورگ",
			        "Stamford", "استمفورد",
			        "Stockholm", "استکهلم",
			        "Stockton", "استاکتون",
			        "Stuttgart", "اشتوتگارت",
			        "Sugar Land", "شوگر لند",
			        "Sunnyvale", "سانی ویل",
			        "Surabaya", "سورابایا",
			        "Surat", "سورات",
			        "Surrey", "ساری",
			        "Suwon-si", "سوون",
			        "Suzhou", "سوژو",
			        "Sydney", "سیدنی",
			        "Tacoma", "تاکوما",
			        "Tallinn", "تالین",
			        "Tampa", "تمپا",
			        "Tangerang", "تانگرانگ",
			        "Taoyuan District", "منطقه تائویوان",
			        "Tbilisi", "تفلیس",
			        "Tel Aviv-Yafo", "تل آویو یافا",
			        "Tempe", "تمپی",
			        "Terrebonne", "تربون",
			        "Thane", "تانه",
			        "The Hague", "لاهه",
			        "The Woodlands", "وودلندز",
			        "Thessaloniki", "تسالونیکی",
			        "Thiruvananthapuram", "تیرووانانتاپورام",
			        "Thornton", "تورنتون",
			        "Thrissur", "تریسور",
			        "Thunder Bay", "تاندر بی",
			        "Tijuana", "تیخوانا",
			        "Tirupati", "تیروپاتی",
			        "Toledo", "تولیدو",
			        "Toronto", "تورنتو",
			        "Toulouse", "تولوز",
			        "Tucson", "توسان",
			        "Tulsa", "تالسا",
			        "Tunis", "تونس",
			        "Turin", "تورین",
			        "Turner", "ترنر",
			        "Udaipur", "اودیپور",
			        "Ulaanbaatar", "اولان باتور",
			        "Ulsan", "اولسان",
			        "Union City", "یونیون سیتی",
			        "Utrecht", "اوترخت",
			        "Vadodara", "وادودارا",
			        "Valencia", "والنسیا",
			        "Vancouver", "ونکوور",
			        "Varanasi", "واراناسی",
			        "Vaudreuil-Dorion", "ودروی دوریون",
			        "Vaughan", "وان",
			        "Verona", "ورونا",
			        "Vicenza", "ویچنزا",
			        "Victoria", "ویکتوریا",
			        "Vienna", "وین",
			        "Vijayawada", "ویجایاوادا",
			        "Vilnius", "ویلنیوس",
			        "Virginia Beach", "ویرجینیا بیچ",
			        "Visakhapatnam", "ویشاکاپاتنام",
			        "Vista", "ویستا",
			        "Walnut Creek", "والنات کریک",
			        "Warsaw", "ورشو",
			        "Washington", "واشینگتن",
			        "Waterloo", "واترلو",
			        "Waukesha", "واوکشا",
			        "West Palm Beach", "وست پالم بیچ",
			        "Wichita", "ویچیتا",
			        "Windsor", "ویندزور",
			        "Winnipeg", "وینیپگ",
			        "Winston-Salem", "وینستون سیلم",
			        "Woodstock", "وودستاک",
			        "Worcester", "ووستر",
			        "Wroclaw", "وروتسواف",
			        "Xiamen", "شیامن",
			        "Yangon", "یانگون",
			        "Yerevan", "ایروان",
			        "Yokohama", "یوکوهاما",
			        "Yongin-si", "یونگین",
			        "Yonkers", "یانکرز",
			        "Yorba Linda", "یوربا لیندا",
			        "Zagreb", "زاگرب",
			        "Zaragoza", "ساراگوسا",
			        "Zhongli District", "منطقه ژونگلی",
			        "Zurich", "زوریخ",
			        CityName
			    )
```

## Dim_Traffic

| Field | Model type | Meaning |
|---|---|---|
| `Traffic_ID` | int64 | Traffic relationship key |
| `Traffic_Source` | string | Acquisition source label |
| `Traffic_Medium` | string | Acquisition medium label |

### Calculated columns

#### Traffic_Medium_FA

```dax
Traffic_Medium_FA =
			
			SWITCH(
			    Dim_Traffic[Traffic_Medium],
			    "organic", "جستجوی ارگانیک",
			    "referral", "ارجاعی",
			    "(none)", "بدون رسانه ثبت‌شده",
			    "(data deleted)", "داده حذف‌شده",
			    "<Other>", "سایر",
			    "cpc", "تبلیغات کلیکی",
			    Dim_Traffic[Traffic_Medium]
			)
```

## Fact_Events

| Field | Model type | Meaning |
|---|---|---|
| `Event_ID` | int64 | Event identifier |
| `Event_Time` | dateTime | Event timestamp |
| `Event_Name` | string | Event type |
| `Customer_Key` | int64 | Customer relationship key |
| `Session_ID` | int64 | Session identifier; cross-fact attribution also uses Customer_Key |
| `Traffic_ID` | int64 | Traffic relationship key |
| `Device_ID` | int64 | Device relationship key |
| `Geography_ID` | int64 | Geographic relationship key |
| `Date_ID` | int64 | Date relationship key; RFM assumes YYYYMMDD |
| `Purchase_Revenue` | double | Recorded revenue amount; currency unverified |
| `Total_Item_Quantity` | int64 | Recorded item quantity |

## Fact_Sessions

| Field | Model type | Meaning |
|---|---|---|
| `Session_ID` | int64 | Session identifier; cross-fact attribution also uses Customer_Key |
| `Customer_Key` | int64 | Customer relationship key |
| `Traffic_ID` | int64 | Traffic relationship key |
| `Device_ID` | int64 | Device relationship key |
| `Geography_ID` | int64 | Geographic relationship key |
| `Date_ID` | int64 | Date relationship key; RFM assumes YYYYMMDD |
| `First_Event_Time` | string | First event timestamp stored as text |
| `Last_Event_Time` | string | Last event timestamp stored as text |
| `Total_Events` | int64 | Source session event count |
| `Session_Duration_Minutes` | double | Source session duration in minutes |
| `Is_Long_Session` | int64 | Source long-session flag; threshold unavailable |
| `Is_Multi_Day_Session` | int64 | Source multi-day flag; derivation unavailable |
| `Is_Extreme_Session` | int64 | Source extreme-session flag; threshold unavailable |
| `session_start` | int64 | Source count of session_start events per session |
| `view_item` | int64 | Source count of view_item events per session |
| `add_to_cart` | int64 | Source count of add_to_cart events per session |
| `begin_checkout` | int64 | Source count of begin_checkout events per session |
| `purchase` | int64 | Source count of purchase events per session |
| `Has_session_start` | int64 | Presence flag for session_start; 1 denotes present |
| `Has_view_item` | int64 | Presence flag for view_item; 1 denotes present |
| `Has_add_to_cart` | int64 | Presence flag for add_to_cart; 1 denotes present |
| `Has_begin_checkout` | int64 | Presence flag for begin_checkout; 1 denotes present |
| `Has_purchase` | int64 | Presence flag for purchase; 1 denotes present |

### Calculated columns

#### Session Duration Group

```dax
'Session Duration Group' =
			
			VAR Duration =
			    Fact_Sessions[Session_Duration_Minutes]
			RETURN
			    SWITCH(
			        TRUE(),
			        ISBLANK(Duration), "نامشخص",
			        Duration < 0, "نامعتبر",
			        Duration < 1, "۰-۱   ",
			        Duration < 3, "۱-۳",
			        Duration < 5, "۳-۵",
			        Duration < 10, "۵-۱۰",
			        Duration < 30, "۱۰-۳۰",
			        "+۳۰"
			    )
```

#### Duration Group Sort

```dax
'Duration Group Sort' =
			
			VAR Duration =
			    Fact_Sessions[Session_Duration_Minutes]
			RETURN
			    SWITCH(
			        TRUE(),
			        ISBLANK(Duration), 7,
			        Duration < 0, 8,
			        Duration < 1, 1,
			        Duration < 3, 2,
			        Duration < 5, 3,
			        Duration < 10, 4,
			        Duration < 30, 5,
			        6
			    )
```

#### Session Purchase Status

```dax
'Session Purchase Status' =
			
			SWITCH(
			    Fact_Sessions[Has_purchase],
			    1, "دارای خرید",
			    0, "بدون خرید",
			    "نامشخص"
			)
```

## Funnel_Stages

| Field | Model type | Meaning |
|---|---|---|
| `Stage_ID` | Not explicitly declared | Funnel stage sort/selector identifier |
| `Stage` | Not explicitly declared | Persian stage label |

Calculated DATATABLE: 1 session start; 2 product view; 3 add to cart; 4 begin checkout; 5 purchase.

## System-generated date tables
Four hidden local date tables and one date template include Date, Year, MonthNo, Month, QuarterNo, Quarter and Day. Their calendar ranges are generated from the related date columns (template uses 2015-01-01).
