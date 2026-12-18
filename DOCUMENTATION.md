# Flagship 1 — E-commerce Revenue, Cohort & Churn Analysis

Full documentation for this project. I am Muhammad Hashir. I built this project in
November 2026. It went live on GitHub on 27 November 2026. This document explains the
whole project end to end. It covers the data, the database, the SQL, the checks, the
Power BI model, and the results. Every number in this document comes from the code, the
databases, or the verified outputs in this repo. I re-ran the full check suite while
writing this document. All 564 checks passed.

One rule runs through the whole project. Revenue means the sum of item prices only.
Freight is a delivery cost. Freight is never added to revenue. Customers are counted by
`customer_unique_id`. They are never counted by `customer_id`. The reason for that rule
is explained in section 4.

## 1. Overview

This is my flagship data analyst project. It studies a real Brazilian e-commerce
marketplace. The marketplace is Olist. I downloaded the public Olist dataset. I loaded
it into a star schema in SQLite. I then answered three business questions with SQL. I
built a Power BI model on top of the same data. I wrote an executive summary and a
one-pager. I verified every headline number three ways.

The project is for three kinds of reader. The first reader is a hiring manager. That
reader wants proof that I can do the full job. The full job means ingest, modelling,
SQL, checks, dashboard design, and honest reporting. The second reader is a business
owner. That reader wants to know where money leaks. That reader also wants to know if
customers come back. The third reader is another analyst. That reader wants to reproduce
every number. So every query is numbered and kept in `sql/`. Every check is a script in
`src/`. One command runs the whole verification suite.

The short answer of the analysis is this. Olist earned BRL 13,494,400.74 in the data
window. That money came from 94,983 customers. Those customers placed 98,199 orders. But
97.0% of customers bought only once. Lifetime value is flat at about BRL 142 per
customer. And 69.99% of customers have churned. So the margin is in freight and
geography. The margin is not in loyalty. Sections 3 and 11 give the full numbers.
Section 12 gives the limits of those numbers.

The tools are SQL, Python, and Power BI. The database engine is SQLite. The SQL uses
CTEs, window functions, and `NTILE`. Python loads the data and runs the checks. Python
also renders the preview charts. Power BI holds the dashboard model and the DAX
measures. There is no `.pbix` file in this repo. A `.pbix` file can only be written by
Power BI Desktop. I did not fake one. The model, the measures, the page layouts, and the
build guide are all here instead. Section 8 explains that in detail.

## 2. Business problem

I set three business questions at the start. They are written in `PLAN.md`. The
questions did not change during the build.

The first question is about revenue leak. Where does revenue leak? A marketplace can
grow revenue and still lose margin. Delivery cost is one common leak. Cancelled orders
counted as revenue is another leak. A few bad categories can also hide inside a good
total. So I measured freight against price. I measured it overall, by band, and by
category. I also restated revenue without cancelled orders. I checked which states and
categories carry the revenue.

The second question is about customers. Which customer cohorts retain, which churn, and
what are they worth? Growth can come from two places. It can come from new customers. It
can also come from old customers buying again. Those two kinds of growth need different
spending. So I built monthly cohorts by first purchase month. I measured retention month
by month. I measured lifetime value per cohort. I built RFM segments. I defined churn
and counted it. I also tested the Black Friday cohort. Discount cohorts are often
expected to retain worse. I checked whether that happened here.

The third question is about action. What three moves lift margin? Analysis without a
decision is only reporting. So the project ends with three recommendations. Each
recommendation names the evidence. Each one names the move. Each one names what success
looks like. The recommendations are in `analysis/recommendations.md`. The executive
summary carries the same three moves on the restated basis.

There is also a trust problem behind the three questions. A headline number is easy to
state and hard to prove. So I set a hard standard for this project. Every headline
number is reconciled three ways. The first way is the published analysis SQL. The second
way is an independent SQL re-derivation. The third way is a pure Python recompute from
the raw CSVs. Section 9 explains how those checks work.

## 3. What it delivers

The project delivers five things.

First, it delivers a clean star schema. The fact table holds 112,650 order items. Four
dimension tables sit around it. The load rejected 0 rows. The schema is in
`sql/schema.sql`. The loader is `src/ingest.py`.

Second, it delivers a numbered SQL query pack. There are 16 numbered queries, `sql/01`
to `sql/16`. Each file answers one business question. The pack covers cohorts,
retention, revenue trend, category revenue, state revenue, freight burden, price
distribution, freight by category, cohort lifetime value, RFM segments, churn,
validation, an LTV re-check, the order-status restatement, the November 2016 gap check,
and the clean trend.

Third, it delivers a verification suite. There are 13 check scripts. Together they run
564 checks. One command runs all of them: `python3 src/run_checks.py`. Section 9 lists
each script and its exact count.

Fourth, it delivers a Power BI dashboard pack. That pack has a model database builder.
It has 13 DAX measure definitions. Twelve are headline measures. One extra measure
carries the all-status footnote figure. It has a build guide, page layouts, and a
publish guide. It has three dashboard page previews. It has four chart previews. Every
measure value is verified in `powerbi/verified_measures.json`.

Fifth, it delivers the written findings. There are 12 analysis notes in `analysis/`. The
executive summary is the final two-page story. The one-pager is the one-page version. It
exists as `docs/one_pager.md` and `outputs/one_pager.pdf`. The architecture diagram
shows the full pipeline. It is `docs/architecture.mmd` with a rendered PNG.

### Verified headline numbers

These are the restated headline numbers. Restated means cancelled and unavailable orders
are excluded. That is the revenue the business actually earned. The source is
`sql/14_order_status_restatement.sql`. The same values sit in
`powerbi/verified_measures.json`.

| Number | Value |
|---|---:|
| Revenue, restated | BRL 13,494,400.74 |
| Orders, restated | 98,199 |
| Customers, restated | 94,983 |
| Average order value, restated | BRL 137.42 |
| Average spend per customer, restated | BRL 142.07 |
| Freight, restated | BRL 2,245,816.19 |
| Freight as share of price, restated | 16.64% |
| Items costing more to deliver than they sell for | 4,100 |
| Repeat buyers, restated | 2,887 (3.04%) |
| One-time buyers, restated | 92,096 (97.0%) |
| Churned customers, restated | 66,476 (69.99%) |
| Active customers, restated | 28,507 (30.01%) |
| At-risk repeat buyers worth saving | 611 |
| Revenue held by those 611 buyers | BRL 168,541.14 |
| Top state share, São Paulo | 38.27% |
| Peak month | Nov 2017, BRL 1,003,862.14 |
| Clean trend total, Jan 2017 to Aug 2018 | BRL 13,449,529.68 |

These are the as-loaded numbers. As-loaded means every order status is counted. I keep
them as a reconciliation footnote. A reader who re-adds the raw files lands on these
totals. Nothing is hidden by the restatement.

| Number | Value |
|---|---:|
| Revenue, as loaded | BRL 13,591,643.70 |
| Freight, as loaded | BRL 2,256,599.44 |
| Orders with items, as loaded | 98,666 |
| Customers with a purchase, as loaded | 95,420 |
| Fact rows | 112,650 |
| Repeat buyers, as loaded | 2,913 |
| Churned customers, as loaded | 66,802 (70.01%) |
| Average spend per customer, as loaded | BRL 142.44 |

The gap between the two revenue figures is small. It is BRL 97,242.96. That is 0.72% of
the as-loaded revenue. Section 7 explains the restatement in full.

## 4. Data

### Source

The data is real public data. It is not sample data. It is not invented data. It is the
Olist Brazilian e-commerce dataset. I downloaded it on 2 November 2026. The source is
the official Olist repository, `olist/work-at-olist-data`, folder `datasets/`, branch
`master`. Those are the same files as the Kaggle dataset called "Brazilian E-Commerce
Public Dataset by Olist". The downloader is `src/download_olist.py`. It checks the
header row of each file before accepting it.

I use five of the Olist files. They are customers, orders, order items, products, and
sellers. The full Olist dataset also has payments and reviews. I did not load those two
files. This project does not need them. No payment or review claim is made anywhere in
the project.

### Licence and attribution

The Olist repository README carries no licence file. So I do not redistribute the raw
CSVs from this repo. The raw files stay as local build input only. Anyone who wants them
runs `src/download_olist.py`. That script fetches them from the official Olist repo. The
data note in `data/README.md` says this plainly. It also tells the reader to check the
Kaggle dataset page licence before sharing raw data anywhere. My analysis and derived
tables carry attribution to Olist. The code and documents in this repo are my own work.
They sit under the `LICENSE` file in the repo root.

### What is in the repo and what is local

The repo holds the code, the SQL, the notes, and the outputs. The repo does not hold the
raw CSVs. The repo does not hold the SQLite databases. The `.gitignore` file excludes
every `*.db` file. Both databases are rebuildable from the scripts. The raw CSVs are
rebuildable from the downloader. Section 10 gives the exact rebuild steps. The preview
PNGs and the one-pager PDF are in the repo. They sit in `outputs/`.

### Rows, period, and grain

These are the five raw files as loaded.

| File | Rows | Grain |
|---|---:|---|
| `olist_customers_dataset.csv` | 99,441 | One row per `customer_id` |
| `olist_orders_dataset.csv` | 99,441 | One row per order |
| `olist_order_items_dataset.csv` | 112,650 | One row per item in an order |
| `olist_products_dataset.csv` | 32,951 | One row per product |
| `olist_sellers_dataset.csv` | 3,095 | One row per seller |

The purchase dates in the fact table run from 2016-09-04 to 2018-09-03. That covers 616
distinct days with item-bearing orders. The date dimension holds 634 dates. It runs from
2016-09-04 to 2018-10-17. The extra 18 dates have orders but no items. Section 7
explains why that matters.

The analysed window is narrower than the raw window. The clean trend runs from Jan 2017
to Aug 2018. That is 20 months. November 2016 holds zero orders in the source file.
September 2018 holds one item-bearing order. October 2018 holds four orders, all
cancelled, none with items. So the early months and the tail are labelled stubs. They
are never plotted as trend points. The reasons are proven in
`analysis/nov2016_gap_check.md` and `analysis/clean_trend_2017_2018.md`.

### The customer identity trap

The customers file has two customer keys. The first key is `customer_id`. The second key
is `customer_unique_id`. This is the most important data fact in the project.
`customer_id` is near-unique per order. There are 98,666 distinct values for 98,666
orders. Counting `customer_id` would show zero repeat buyers. That answer would be
false. `customer_unique_id` identifies the person. There are 96,096 distinct people in
the customers file. Of those, 95,420 have at least one item-bearing order. The other 676
people have no fact row. They belong to no cohort and no segment. I note them instead of
hiding them. Every cohort, RFM, and churn query joins through `dim_customer` and groups
by `customer_unique_id`.

### Real mess in the data

The data has real gaps. I kept them visible instead of patching them. There are 610
products with no category name. Items on those products number 1,603. They appear as
their own category group. They are never dropped from a total. There are 74 category
values in total, counting the empty category as one group. Order status has 8 distinct
values. They are delivered, shipped, canceled, invoiced, processing, unavailable,
approved, and created. Only 7 of those statuses appear on fact rows. The `created`
status has no item-bearing orders. Item prices run from BRL 0.85 to BRL 6,735.00.
Freight values run from BRL 0.00 to BRL 409.68. No item has a price of zero.

### The one synthetic thing, stated exactly

One small synthetic fixture exists in the project history. I used it on 1 November 2026
to test the loader. It had 3 customers, 2 products, and 1 seller. It had 4 items,
including 1 negative-price item and 1 orphan item. That fixture is not Olist data. It is
not shipped in `data/`. No number in this project comes from it. The loader docstring in
`src/ingest.py` records it. Everything else in the project is the real Olist load.

## 5. Architecture / pipeline

The pipeline has six layers. The diagram in `docs/architecture.mmd` shows them. The
notes in `docs/architecture_notes.md` explain them. Every claim in the diagram is
checked by code. That checker is `src/check_architecture.py`.

Layer 1 is the source. The source is the public Olist extract. `src/download_olist.py`
fetches the five CSVs. It verifies the header of each file. The files land in
`data/raw/`. A file that already exists and is large enough is skipped. So the download
step is safe to re-run.

Layer 2 is ingest. `src/ingest.py` reads the five CSVs. It checks each order item before
loading it. Items with an unknown customer are rejected. Items with an unknown product
are rejected. Items with an unknown seller are rejected. Items with a missing order date
are rejected. Items with a missing or negative price are rejected. Every rejection is
counted and printed with its reason. Nothing is dropped silently. On the real Olist
load, 112,650 items were kept. Zero items were rejected. The checks ran. They simply
found nothing to reject.

Layer 3 is the store. The store is a SQLite star schema. The database file is
`data/processed/f1.db`. The schema is `sql/schema.sql`. Section 6 describes every table.

Layer 4 is analysis. Sixteen numbered SQL files answer the business questions. The
validation queries re-derive the headlines. The restatement query produces the headline
basis. The clean trend query produces the chart series.

Layer 5 is the Power BI model. `powerbi/build_model.py` builds a second database. That
file is `powerbi/f1_powerbi.db`. It copies the star schema. It adds an order-status
dimension. It adds the status onto the fact table. The DAX measures in
`powerbi/measures.dax` read that model. The restatement lives in the measures. It is a
filter, not a deleted fact. So the all-status footnote stays provable from the model.

Layer 6 is publish. Three dashboard pages are specified and previewed. The executive
summary and one-pager carry the story. The `.pbix` step is still open. It needs Power BI
Desktop on a Windows machine. The diagram shows it as a dashed pending box. The
published report link slot is empty on purpose. An empty slot is honest. A fake link
would not be.

There is no scheduler in this pipeline. There is no live connection. The data is a
frozen historical extract. It ends in August 2018. There is nothing new to refresh.
Rebuilding is a manual, scripted sequence. Section 10 lists it in five steps.

## 6. Database design

### The analysis star schema

The analysis database is `data/processed/f1.db`. It has one fact table and four
dimension tables. The grain of the fact table is one row per order item. That matches
the grain of the Olist order items file.

`fact_order_items` holds 112,650 rows. Its columns are `order_id`, `order_item_id`,
`customer_id`, `product_id`, `seller_id`, `date_id`, `price`, and `freight_value`. The
primary key is the pair (`order_id`, `order_item_id`). `price` and `freight_value` are
real numbers. Both carry a check that the value is not negative. The four key columns
reference the dimension tables.

`dim_customer` holds 99,441 rows. Its primary key is `customer_id`. It also holds
`customer_unique_id`, `customer_state`, and `customer_city`. The unique id is the person
key. The state column drives the geography analysis. The zip code prefix from the raw
file is not loaded. This project does not use it.

`dim_product` holds 32,951 rows. Its primary key is `product_id`. It holds the category
name. It also holds weight and the three size columns. The category name is in
Portuguese, as Olist publishes it. I kept the original names, such as `beleza_saude` and
`eletronicos`. Renaming them would break traceability to the source. The name length,
description length, and photo count columns from the raw file are not loaded.

`dim_seller` holds 3,095 rows. Its primary key is `seller_id`. It holds seller state and
seller city. Seller analysis was in the early plan. The final query pack does not rank
sellers. The dimension is still loaded and complete. Every fact row joins to a real
seller.

`dim_date` holds 634 rows. Its primary key is `date_id`, a text date `YYYY-MM-DD`. It
holds year, month, and quarter as integers. It is built from the distinct purchase dates
in the raw orders file. That makes it a presence spine of the orders file. It is not a
full calendar spine. November 2016 has no row in it. That is correct, because the source
has no such orders. But it means a month query must not rely on `dim_date` alone to list
months. An empty month would vanish silently. The gap check in `sql/15` proves this
point.

There are no orphan fact rows. Every fact row joins to its customer, product, seller,
and date. The distinct orders in the fact table number 98,666. The distinct products
number 32,951. The distinct sellers number 3,095. So every product and every seller in
the dimensions appears in at least one order item.

The schema loads into SQLite as written. The column names follow the Olist source names.
That keeps the ingest mapping simple. The early plan sketched PostgreSQL. The delivered
build runs on SQLite. The diagram and this document show what was built.

### The Power BI model database

The model database is `powerbi/f1_powerbi.db`. It starts as a copy of the analysis star.
All five tables keep their exact row counts. Then the builder adds two things.

The first addition is `dim_order_status`. It holds 8 rows, one per Olist order status.
Its columns are `order_status`, `is_restated`, and `status_group`. `is_restated` is 0
for canceled and unavailable. It is 1 for the other six statuses. That flag is the
restatement definition in data form.

The second addition is an `order_status` column on `fact_order_items`. Every fact row
carries a status. Zero fact rows are missing a status. The builder fails loudly if a
fact order has no status in the raw orders file. An index on the new column speeds up
the filters.

The fact table still holds all 112,650 rows. No row is deleted to make the headline.
Each headline DAX measure filters `is_restated = 1`. That design keeps both revenue
figures in one model. The restated figure is the headline. The all-status figure is the
footnote. Both are provable from the same tables.

### Relationships

The Power BI relationships are many-to-one. The fact table points at each dimension.
Customer, product, seller, date, and order status each join from the fact side.
Cross-filter direction is single for all five. The build guide warns against
bi-directional filtering. It would double-count customers across states. One extra
column is added in Power Query at build time. That column is `order_year_month` on
`dim_date`. It is the first seven characters of `date_id`. The trend chart and the peak
month measure use it. It does not exist in the SQLite model file. The build guide tells
the builder to create it.

## 7. Transformation & analysis logic

### Definitions locked before analysis

I locked the definitions before computing results. They live in
`analysis/cohort_definitions.md`. A cohort is a customer's first purchase month.
Membership is fixed at first purchase. It never moves. A customer is active in a month
with at least one order in that calendar month. A retention cell is the share of a
cohort active in the m-th month after the first purchase month. Month 0 is 100% by
construction. Churn means no purchase in the six months before the cut-off date. The
cut-off date is 2018-10-17. So a churned customer's last purchase is before 2018-04-17.
At-risk means the last purchase was three to six months before the cut-off. That window
is 2018-04-17 to 2018-07-17.

Right-censoring is stated wherever it bites. Cohorts from June 2018 onward have fewer
observable months. The dataset ends before their later months exist. A blank cell there
means missing, not zero. It must not be read as churn.

### Revenue, freight, and the restatement

Revenue is always `SUM(price)`. Freight is always reported separately. The headline
basis excludes two order statuses. Those statuses are canceled and unavailable. I spell
canceled with one L here because that is the value in the Olist data. The filter is
`order_status NOT IN ('canceled', 'unavailable')`.

The restatement is built in `sql/14`. The star schema carries no order status. So the
query loads status from the raw orders file into a staging table. It joins that table to
the fact table. It then computes every headline three ways. The three ways are all
statuses, restated, and delivered only.

Delivered only is shown for comparison. It is not the headline. Delivered-only revenue
is BRL 13,221,498.11. That figure drops 1,721 in-flight orders. Those orders were
shipped, invoiced, processing, or approved at the cut-off. They are real orders, not
lost sales. Dropping them would understate the business.

The cancelled and unavailable orders need care too. In the raw orders file they number
1,234 orders. That is 1.24% of all 99,441 raw orders. But 767 of them have no items at
all. They carried no revenue. Only 467 of them reach the fact table. Those 467 orders
carry BRL 97,242.96. That is the true size of the restatement. It is 0.72% of as-loaded
revenue.

Per-status revenue on fact rows is as follows. Delivered is BRL 13,221,498.11 on 96,478
orders. Shipped is BRL 150,727.44 on 1,106 orders. Canceled is BRL 95,235.27 on 461
orders. Invoiced is BRL 61,526.37 on 312 orders. Processing is BRL 60,439.22 on 301
orders. Unavailable is BRL 2,007.69 on 6 orders. Approved is BRL 209.60 on 2 orders.
Those rows sum exactly to the as-loaded headline. Restated plus excluded also sums to
the headline. Nothing is lost or created by the filter.

### The revenue leak queries

`sql/03` builds the monthly revenue trend. It groups fact rows by year and month. It
reports orders, items, revenue, freight, average order value, and month-on-month growth.
Growth uses the `LAG` window function. `sql/16` later replaces it for charting. The
reason is the stub months at both ends. `sql/03` still shows the full loaded shape
honestly.

`sql/04` ranks revenue by product category. Share uses a window sum over all categories.
So the shares reconcile to 100%. Rank uses the `RANK` window function. On the as-loaded
basis the top category is `beleza_saude` at BRL 1,258,681.34. That is 9.26% of revenue.
On the restated basis it is BRL 1,255,695.13. That is 9.31% of restated revenue. No
single category dominates the business. The top five categories together hold about 36%
of as-loaded revenue.

`sql/05` ranks revenue by customer state. Customers are counted by `customer_unique_id`.
There are 27 state groups. São Paulo leads on both bases. As loaded, São Paulo is BRL
5,202,955.05, or 38.28%. Restated, São Paulo is BRL 5,163,867.22, or 38.27%. The top
three states are São Paulo, Rio de Janeiro, and Minas Gerais. Together they hold 63.35%
of restated revenue. The business is diversified by product. It is concentrated by
place.

`sql/06` bands items by freight as a share of price. There are four bands. The low band
is under 20%. It holds 48,809 items as loaded. The moderate band is 20% to 50%. It holds
44,844 items. The high band is 50% to 100%. It holds 14,878 items. The over-100% band
holds 4,119 items as loaded. Those items carry BRL 72,613.86 of price. They carry BRL
100,273.81 of freight. Each one costs more to deliver than it sells for. On the restated
basis the over-100% count is 4,100.

`sql/07` bands items by price. The median item price is BRL 74.99. Items under BRL 100
are 64.06% of all items. They carry only 27.23% of revenue. Items at BRL 500 or more are
2.88% of items. They carry 22.03% of revenue. This is a low-ticket business with a
high-ticket tail. Low-ticket volume plus freight is where margin leaks.

`sql/08` crosses freight burden with category. This query found the leak's address.
Among categories with 500 or more items, `eletronicos` is the clear outlier. Restated,
its freight is 29.50% of price. It has 2,755 restated items. Of those, 611 cost more to
deliver than they sell for. That is 22.18% of the category. The next-worst large
category on that share is `telefonia` at 9.50% restated. Tiny categories show extreme
rates on tiny bases. I flag those as footnotes, not strategy. The safe contrast is
`relogios_presentes`. Restated, it earns BRL 1,198,185.21 at 8.35% freight. Only 30 of
its items sit over the 100% line. The leak is a product-physics story. It is not a
whole-business story.

### Cohort and lifetime value logic

`sql/01` counts new customers per cohort month. It finds each person's first purchase
date. It groups those dates by month. There are 23 cohort months as loaded. They run
from Sep 2016 to Aug 2018. There is no Nov 2016 cohort. The largest cohort is Nov 2017.
As loaded it holds 7,217 new customers. Restated it holds 7,188 customers. The smallest
cohorts are Sep 2016 with 3 customers and Dec 2016 with 1 customer. The dataset's first
months are a trickle, not a launch.

`sql/02` builds the retention matrix shape. It lists active customers per cohort and
active month. The check work verified 220 cohort-by-month cells. Month-1 retention is
near zero everywhere. Restated, the Nov 2017 cohort retains 0.56% in month 1. The Oct
2017 cohort retains 0.71%. As loaded, those figures are 0.55% and 0.70%. The Black
Friday hypothesis fails in an interesting way. Discount buyers do not retain worse.
Nothing retains, so the gap is invisible.

`sql/09` computes lifetime value per cohort. Lifetime value here means total revenue per
customer over the observed window. It is not a forecast. It is not discounted. As
loaded, overall lifetime value is BRL 142.44. Restated, it is BRL 142.07. For every
cohort with more than 300 customers, restated lifetime value sits between about BRL 131
and BRL 163. As loaded, that band is BRL 131 to BRL 167. The Nov 2017 cohort is worth
BRL 140.30 per customer on the restated basis. Size bought revenue, not better
customers. Repeat-buyer share peaks at 7.29% in the Jan 2017 cohort, as loaded. It falls
to 2% to 4% for most of 2017 and 2018. Average orders per customer never exceeds 1.09 in
any cohort with more than 300 customers.

`sql/13` re-derives the same cohort values a different way. `sql/09` uses CTEs and
string month maths. `sql/13` uses temp tables and `strftime`. Retention there uses
interval membership. Both paths land on the same per-cohort numbers. Section 9 covers
the checker that compares them.

### RFM and churn logic

`sql/10` builds RFM per unique customer. Recency is days from last purchase to
2018-10-17. Frequency is the order count. Monetary is total spend. Quintile scores from
1 to 5 come from `NTILE(5)`. The recency score is reversed. So 5 means most recent. Each
score bucket holds 19,084 customers by construction.

The frequency score is not used for segments. That is a deliberate, documented decision.
As loaded, 92,507 customers share frequency 1. `NTILE` still forces them across five
buckets. Buckets 1 to 4 end up 100% one-time buyers. Bucket 5 mixes 16,171 one-time
buyers with all 2,913 repeat buyers. A frequency score of 5 says nothing here. Segments
built on it would label about 16,000 one-time buyers as champions. So segments use the
recency score plus the actual order count. The frequency score stays in the query as a
documented diagnostic only.

There are nine segments. They are exhaustive and mutually exclusive. Every customer
lands in exactly one segment. The segment table below is on the as-loaded basis. That is
the basis `sql/10` and `sql/11` run on. The restated headline counts sit in section 3.

| Segment | Customers | Revenue (BRL) |
|---|---:|---:|
| Recent One-Time | 36,923 | 5,197,945.66 |
| Lost | 18,626 | 2,590,812.41 |
| At-Risk One-Time | 18,496 | 2,635,404.28 |
| Fading One-Time | 18,462 | 2,404,189.49 |
| Loyal | 1,117 | 277,634.98 |
| Potential Loyalists | 622 | 158,616.09 |
| At-Risk | 588 | 153,619.78 |
| Hibernating | 458 | 114,708.54 |
| Champions | 128 | 58,712.47 |

The four one-time segments hold 92,507 customers. That is 96.95% of all customers as
loaded. They hold BRL 12,828,351.84, or 94.38% of revenue. The five repeat-buyer
segments hold 2,913 customers. They hold BRL 763,291.86, or 5.62% of revenue. Repeat
buyers spend BRL 262.03 on average. One-time buyers spend BRL 138.67 on average.
Champions is only 128 people. Their average spend is BRL 458.69. That is about 3.2 times
the overall average. But 128 people cannot carry a retention strategy.

`sql/11` computes churn and the at-risk group. As loaded, churned customers number
66,802. That is 70.01% of purchasing customers. Active customers number 28,618.
Restated, churned customers number 66,476. That is the 69.99% headline. Churn by
first-purchase cohort year tells the story. The 2016 cohort churned at 98.71% as loaded.
The 2017 cohort churned at 99.23% as loaded. The 2018 cohort shows 45.50%. That low 2018
rate is a censoring artefact. Most 2018 first-buyers bought within six months of the
cut-off, so they count as active by construction. They have not had time to churn yet.

The at-risk split is the most misread number in this kind of analysis. As loaded,
at-risk customers number 18,594. Revenue attached to them is BRL 2,751,210.98. But only
617 of them are repeat buyers. Their revenue is BRL 169,495.02. The other 17,977 are
one-time buyers. Restated, at-risk customers number 18,536. The saveable repeat buyers
number 611. Their revenue is BRL 168,541.14. Reporting the full BRL 2.73 million as
revenue at risk would mislead whoever reads the dashboard. The defensible figure is the
repeat-buyer part.

Two unrelated numbers in this project are both 611. One is the 611 electronics items
over the freight line. The other is the 611 at-risk repeat buyers. Same number,
different things. I warn about this in the README, the summary, and the one-pager. They
must never be mixed.

### The cut-off sensitivity

The churn cut-off needs one honest warning. The last item-bearing purchase is
2018-09-03. The 16 orders after that date are all cancelled. None of them has items. So
the 44 days to 2018-10-17 are dead time. No customer could buy in those days. Every
recency carries a 44-day floor. Mean recency is 287.5 days as loaded. Recency ranges
from 44 to 773 days.

If the cut-off were 2018-09-03 instead, 10,026 customers would flip from churned to
active. As-loaded churn would be 56,776 customers, or 59.50%. So the honest churn range
is about 59.50% to 69.99%. The headline stays 69.99% under the locked definition. Even
the low end says three in five customers never return. The conclusion does not depend on
the cut-off choice.

### The clean trend logic

`sql/16` builds the chart series. It covers Jan 2017 to Aug 2018. It uses restated
revenue. It reports orders, items, freight, average order value, month-on-month growth,
year-on-year growth, and cumulative revenue. The 20 months sum to BRL 13,449,529.68. Add
the 2016 stub of BRL 44,726.06. Add the Sep 2018 stub of BRL 145.00. The total is BRL
13,494,400.74. That is the restated headline exactly. The series reconciles to the cent.

`sql/15` proves the November 2016 gap. The raw orders file holds zero November 2016
orders. September 2016 holds 4 raw orders. October 2016 holds 324 raw orders. December
2016 holds 1 raw order. All of 2016 is 329 orders and BRL 49,785.92 as loaded. That is
0.37% of as-loaded revenue. The gap is in the source. Nothing was lost in the ingest.
Filling that month with anything would invent data.

### DAX logic

The DAX file holds 13 measure definitions. Total Revenue (Restated) sums price with the
`is_restated = 1` filter. Total Revenue (All Statuses) sums price with no filter. That
second measure is the footnote figure. Total Orders (Restated) counts distinct order
ids. Total Customers (Restated) counts distinct `customer_unique_id` values under the
filter. Total Freight (Restated) sums freight value. Freight % of Revenue divides
freight by revenue. Avg Order Value divides revenue by orders. Avg Spend per Customer
divides revenue by customers. Repeat Buyer Rate counts customers with more than one
restated order, divided by all restated customers. Items Over 100% Freight counts
restated fact rows where freight exceeds price. SP Revenue Share filters revenue to São
Paulo state. Peak Month Revenue takes the maximum monthly revenue. It needs the
`order_year_month` column from section 6.

Churn Rate is the one measure that is not a live formula. It is a verified constant,
0.6999. The six-month lookback needs a calculated column. The build guide does not build
that column. So the constant is documented in the DAX file. Its value is recomputed by
`powerbi/build_model.py`. It is re-checked by `src/check_powerbi_model.py`. If the model
is rebuilt from newer data, the constant must be updated from the build output. It must
never be retyped from memory.

## 8. Outputs

### Dashboard pages

The dashboard has three pages. Each page is specified in `powerbi/page-layouts.md`. Each
page has a rendered preview in `outputs/`. The previews are drawn by
`src/render_dashboard_pages.py`. Every number on them comes from the model database. KPI
cards read `powerbi/verified_measures.json`. All figures on the pages are restated.

Page 1 is the overview page. Its preview is `outputs/page1_overview.png`. It shows five
KPI cards. They are revenue, orders, customers, average order value, and churn rate. The
main chart is monthly revenue, Jan 2017 to Aug 2018. The side chart is revenue by
category, top 10. The top category bar is `beleza_saude` at BRL 1,255,695.13 restated. A
text box labels the two stub periods.

Page 2 is the revenue leak page. Its preview is `outputs/page2_revenue_leak.png`. It
shows freight, freight share, and over-100% items. The main chart is freight share by
category. Only categories with 500 or more items are shown. `eletronicos` leads at
29.50% restated. The side chart is revenue by state, top 10. São Paulo leads at 38.27%.
The lower visual is a price-versus-freight scatter. It samples the restated items.
Points above the diagonal are the over-100% items.

Page 3 is the cohorts and churn page. Its preview is `outputs/page3_cohorts_churn.png`.
It shows repeat buyer rate and churn rate. It shows the saveable at-risk revenue, BRL
168,541.14 from 611 repeat buyers. The main visual is the cohort retention matrix. In
Power BI that matrix is a pasted table from `sql/02`. Power BI has no native cohort
matrix visual. The side chart is lifetime value by cohort. It shows the flat BRL 131 to
BRL 163 restated band.

Every page carries the same footnote bar. It names the Olist source and window. It
states the restatement and its size. It gives the all-status total. A reader cannot
quote the wrong basis by accident.

### Chart previews

Four single-chart previews sit beside the page previews.
`outputs/preview_monthly_revenue.png` is the clean trend. Its 20 months total BRL
13,449,529.68. `outputs/preview_revenue_by_category.png` is revenue by category.
`outputs/preview_revenue_by_state.png` is revenue by state.
`outputs/preview_freight_by_category.png` is freight share by category.
`src/render_powerbi_previews.py` draws all four. They use restated figures from the
model database. They exist so the model is proven before anyone opens Power BI Desktop.

### Written outputs

`analysis/executive_summary.md` is the final summary. It carries the headline, the
story, the three moves, and the caveats. Every figure in it is on the restated basis.
`docs/one_pager.md` is the one-page version. `outputs/one_pager.pdf` is the same
one-pager as a PDF. It is exactly one page, A4. `src/build_one_pager.py` builds it with
reportlab. Its numbers come from `verified_measures.json` or from named verified
analysis figures.

The other analysis notes are the working record. Each one is tied to its SQL file. The
Phase A, B, and C notes report as-loaded figures. They say so in their own text. The
publish-facing documents report restated figures. That split is deliberate. The early
notes are the analysis record. The summary, README, and one-pager are the publish story.
Section 12 returns to this point.

### Power BI pack

`powerbi/build_model.py` builds the model database. It also writes
`powerbi/verified_measures.json`. That JSON file holds 22 verified values. They cover
revenue, orders, customers, freight, rates, churn, repeat buyers, peak month, and the
status counts. `powerbi/measures.dax` holds the 13 measure definitions. Each one carries
its verified value in a comment. `powerbi/build-guide.md` covers import, relationships,
measures, the three pages, and publish steps. It estimates about 20 minutes in Power BI
Desktop. `powerbi/page-layouts.md` fixes the exact page layout.
`powerbi/publish-guide.md` covers publishing, sharing, and the 16-row verification
checklist. It also states the licence reality plainly. Publishing to the Power BI
Service needs a Pro licence or a Premium workspace. A free account can build and view
the file locally. It cannot publish. The honest fallback is the file plus the previews.
No published link is claimed anywhere.

There is no `.pbix` file in this repo. That is stated in the README, the guides, the
one-pager, and the architecture diagram. A checker also proves no `.pbix` exists in the
project. When the file is built on a Windows machine, the link goes into the README
dashboard section. The 16 checklist values must then be ticked against the live
published pages.

### Architecture output

`docs/architecture.mmd` is the diagram source. GitHub renders it natively.
`outputs/architecture_diagram.png` is the rendered preview. `docs/mmdc-config.json`
holds the render settings. `docs/architecture_notes.md` explains the six layers. It also
lists what the diagram does not show. That list includes the missing `.pbix`, the
missing live connection, and PostgreSQL. The diagram shows what was actually built.

## 9. Data-quality checks

The suite has 13 check scripts. Together they run 564 checks. `src/run_checks.py` runs
them in order. It stops at the first failing script. It prints the script name before
each run. A missing prerequisite file is a clean failure. The failure message names the
rebuild step. It is never a raw traceback.

I ran the full suite while writing this document. All 564 checks passed on the project
as it stood. I also rebuilt the project from the raw CSVs in a clean copy. I deleted
both databases and the generated outputs. I re-ran ingest, the model builder, both
render scripts, and the one-pager builder. Then I ran the full suite again. All 564
checks passed on the clean rebuild too. Adding this documentation file breaks no check.
No check counts files in the repo root. The file-count checks cover `sql/`, `src/`,
`analysis/`, and `outputs/` only.

These are the 13 scripts and their exact counts.

| Script | Checks | What it proves |
|---|---:|---|
| `src/validate_headlines.py` | 11 | 11 headlines agree three ways |
| `src/check_rfm.py` | 30 | RFM base, segments, churn, at-risk |
| `src/check_order_status.py` | 36 | Restatement, SQL versus Python |
| `src/check_ltv_recheck.py` | 13 | Per-cohort LTV, three paths |
| `src/check_nov2016_gap.py` | 26 | Nov 2016 gap is in the source |
| `src/check_clean_trend.py` | 25 | Clean trend, SQL versus Python |
| `src/check_powerbi_model.py` | 34 | Model integrity and measure values |
| `src/check_dashboard_pages.py` | 29 | Page KPIs and chart totals |
| `src/check_phase_e_publish.py` | 70 | Publish guide and README figures |
| `src/check_architecture.py` | 62 | Diagram claims against reality |
| `src/check_one_pager.py` | 46 | One-pager numbers and PDF shape |
| `src/check_executive_summary.py` | 110 | Summary figures on restated basis |
| `src/check_phase_f_polish.py` | 72 | README figures, counts, checklist |
| Total | 564 |  |

The strongest checks are the independent recomputes. `src/validate_headlines.py`
compares three sources. The first source is the published Phase B and C number. The
second source is `sql/12`, written differently from the queries it checks. Churn there
uses set difference. Repeat buyers use `HAVING` instead of window counts. The third
source is pure Python from the raw CSVs. It uses no database and no ingest script. All
11 headlines agree to the cent and the customer. That script also rewrites
`analysis/validation_notes.md`. The rewritten file is byte-identical to the shipped one.

The same two-path pattern repeats across the suite. `src/check_order_status.py` runs
`sql/14` against the database opened read-only. Order status goes into a temporary
staging table. The live database is never written to. Then pure Python recomputes the
same headlines. `src/check_nov2016_gap.py` and `src/check_clean_trend.py` follow the
same pattern. `src/check_ltv_recheck.py` compares `sql/09`, `sql/13`, and a pure Python
recompute. Money tolerance there is BRL 0.01. Percentage tolerance is 0.01 points.

The document checks matter as much as the number checks.
`src/check_executive_summary.py` recomputes every figure in the summary from the model
database. It also checks that old as-loaded strings are absent. `src/check_one_pager.py`
checks the markdown and the PDF. It proves the PDF is exactly one page.
`src/check_phase_f_polish.py` checks the README figures, the file counts, and the
locked-numbers table. It also checks that the README check total equals the sum of the
suite counts. So the 564 figure cannot drift silently.

Two limits of the suite deserve plain words. First, the checks pin this dataset. They
assert exact Olist numbers. A different extract would fail them by design. That is
correct for a verification suite. It means the suite proves these numbers, not that the
code is a general product. Second, the DAX text is never executed by Power BI here. The
checkers recompute measure values in SQL. They check the DAX definitions exist and
match. Only Power BI Desktop can prove the DAX runs. That proof waits for the `.pbix`
build.

## 10. How to run / reproduce

You need Python 3.12. The pinned packages are in `requirements.txt`. They are
matplotlib, reportlab, and pypdf. Everything else is the Python standard library. SQLite
comes with Python. The rebuild takes five steps from a fresh clone.

Step 1: install the packages and download the data.

```bash
pip install -r requirements.txt
python3 src/download_olist.py
```

The downloader fetches the five Olist CSVs. It writes them into `data/raw/`. It verifies
each header row. Files that already exist are skipped.

Step 2: build the analysis database.

```bash
python3 src/ingest.py --source-dir data/raw --db data/processed/f1.db
```

Expect 99,441 customers, 32,951 products, 3,095 sellers, 634 dates, and 112,650 fact
rows. Expect 0 rejected items.

Step 3: build the Power BI model.

```bash
python3 powerbi/build_model.py
```

This writes `powerbi/f1_powerbi.db`. It also rewrites `powerbi/verified_measures.json`.
Expect restated revenue BRL 13,494,400.74. Expect 98,199 orders and 94,983 customers.

Step 4: render the outputs.

```bash
python3 src/render_powerbi_previews.py
python3 src/render_dashboard_pages.py
python3 src/build_one_pager.py
```

This redraws the four chart previews, the three page previews, and the one-pager PDF.
The architecture PNG is rendered separately. Its command is in
`docs/architecture_notes.md`. It needs the mermaid command-line tool.

Step 5: run the full verification suite.

```bash
python3 src/run_checks.py
```

Expect the final line to report 564 checks, all passed. Any single check script can also
run on its own. The README lists each one with its count. Any SQL file can run against
the database directly. For example, `sqlite3 data/processed/f1.db <
sql/01_cohort_sizes.sql`. Two SQL files need a staging table first. Those are `sql/14`
and `sql/16`. Their headers explain the staging load. Their check scripts do it
automatically and read-only.

One warning about re-rendered images. Chart PNG bytes depend on the matplotlib version.
A rebuild can produce different bytes with identical numbers. The check suite verifies
the numbers, not the bytes. The shipped PNGs are the November 2026 renders.

## 11. Results

### Growth is volume, not basket size

Revenue grew because more people ordered. It did not grow because anyone spent more.
January 2017 revenue was BRL 120,098.27 restated. That month had 787 orders. Average
order value was BRL 152.60. That was the highest month in the clean series. Through
2018, monthly revenue sat in a band of about BRL 838,000 to BRL 994,000. Monthly orders
ran from 6,145 to 7,187. Average order value sat in a BRL 126 to BRL 145 band. Orders
grew about eight to nine times. Basket size did not grow at all.

The year totals make the same point. Restated revenue in 2017 was BRL 6,108,492.27. That
came from 44,375 orders. January to August 2018 brought BRL 7,341,037.41. That came from
53,530 orders. Eight months of 2018 beat all of 2017. But no 2018 month beat November
2017. That peak month brought BRL 1,003,862.14. It had 7,421 orders and 8,626 items. It
alone was 16.4% of 2017 restated revenue.

Year-on-year growth decelerated through 2018. January 2018 grew 687.24% on a tiny base.
February grew 242.05%. March grew 166.34%. April grew 180.80%. May grew 97.33%. June
grew 100.80%. July grew 78.36%. August grew 49.38%. The August figure is the honest
current growth rate. The January figure must never be quoted alone. First-half 2018 beat
first-half 2017 by 177.88%. That comparison carries a base-effect warning. First-half
2017 was the ramp.

### Customers are bought, not kept

Restated, 92,096 of 94,983 customers bought once. That is 97.0%. Repeat buyers number
2,887, or 3.04%. Lifetime value is flat across cohorts. The restated band is about BRL
131 to BRL 163 per customer for cohorts over 300 customers. The overall figure is BRL
142.07. No cohort is worth dramatically more than another.

The Nov 2017 Black Friday cohort is the test case. Restated, it holds 7,188 customers.
It brought BRL 1,008,457.51 of revenue. That is BRL 140.30 per customer. Its month-1
retention is 0.56%. October 2017 retained 0.71% in month 1. The discount cohort is not
worse. Retention is near zero for every cohort. In the fully observed early cohorts,
about 98.6% to 99.2% of customers have churned. Given a year or more of follow-up,
essentially every customer is gone.

Churned and active customers spend almost the same. As loaded, churned customers spent
BRL 141.19 on average. Active customers spent BRL 145.37 on average. Churn is not
concentrated among low spenders. It is spread evenly, because almost everyone churns.
Average spend is also flat across one-time segments. It runs from BRL 130.22 to BRL
142.49 as loaded. Recency does not predict spend for one-time buyers.

### Freight is the leak

Restated freight is BRL 2,245,816.19. That is 16.64% of price. A total of 4,100 restated
items cost more to deliver than they sell for. The leak is concentrated in electronics.
Restated `eletronicos` freight is 29.50% of price. Its over-100% rate is 22.18%. That is
more than double the next large category. The biggest freight bills sit in other
categories. They are big because those categories sell more. Their rates are not the
worst. Fixing delivery pricing starts with electronics. It does not start with the
biggest bill.

The recommendation is category-level delivery pricing. Options are a minimum order
value, a delivery surcharge on low-price electronics, or a free-delivery threshold. The
target is an over-100% rate near 9% for electronics, like `telefonia`. The wider target
is freight share near 14%, down from 16.64%. That gap is worth roughly BRL 350,000
across a dataset this size. The maths is 2.64 points of restated revenue. That is about
BRL 356,000. No product price needs to change. One follow-up is named but not assumed.
The weight column could show whether heavy items drive the electronics problem. If they
do, the fix is a weight band, not a category surcharge. I did not run that join in this
project.

### Geography concentrates the business

São Paulo holds 38.27% of restated revenue. The top three states hold 63.35%. No
category holds even 10% of revenue. The top category holds 9.31% restated. So a São
Paulo disruption is a revenue disruption. There is no evidence São Paulo customers are
better. Lifetime value is flat everywhere. There are simply more customers there. The
recommendation is to shift marginal acquisition spend to Rio de Janeiro and Minas Gerais
first. Then measure cost per acquired customer by state. The test is which state
acquires cheapest. It is not which state buys most. Success means São Paulo share below
35% while total revenue still grows.

### Only 611 customers are plausibly saveable

Restated at-risk customers number 18,536. Only 611 of them are repeat buyers. Those 611
hold BRL 168,541.14. The rest bought exactly once. There is nothing to retain there. The
recommendation is win-back offers to the 611 only. Never a broad campaign to all 18,536.
Even a 10% save rate is about 61 customers. That is roughly BRL 17,000 of repeat
revenue. The campaign costs almost nothing to target. Revenue at risk must be reported
as BRL 168,541.14. The bigger BRL 2.73 million figure is one-time revenue. It was never
going to repeat.

### The three moves together

The order of the moves follows the evidence. Lifetime value is flat. Retention is near
zero. So the business cannot grow by keeping customers better. It grows by making each
order cheaper to serve. It grows by finding customers in new places. It spends retention
money only where a second order is plausible. That is freight first, geography second,
and the 611 repeat buyers third.

## 12. Limitations & honest notes

The Power BI report is not published yet. There is no `.pbix` file in this repo. The
model, measures, layouts, and previews are done. The file itself needs Power BI Desktop
on Windows. Publishing also needs a Pro licence or Premium workspace. Until then, the
README link slot stays empty. The DAX has not been executed inside Power BI. Its values
are verified by SQL recompute instead.

The data is a frozen historical extract. It ends in August 2018. Nothing in this project
is live. There is no scheduled refresh. Order status is a snapshot from download day. An
order marked shipped then may have delivered since. The findings describe that window.
They do not describe Olist today.

Churn depends on the cut-off date. The headline is 69.99% at 2018-10-17. At 2018-09-03
it would be about 59.50%. The 44 dead days at the end of the extract put a floor under
every recency. I report the range, not just the headline. The conclusion survives either
cut-off.

Recent cohorts are right-censored. 2018 cohorts had less time to buy again. Their repeat
share and churn rate look different for that reason alone. The honest comparison set is
cohorts up to Dec 2017. Tiny early cohorts need the same care. Sep 2016 has 3 customers
as loaded. Dec 2016 has 1 customer. Their per-customer figures are not comparable to
later cohorts. November 2016 and September 2018 are stubs. They are labelled, never
plotted as trend points.

Lifetime value here is observed revenue per customer. It is not a predictive model. It
has no discounting and no margin. It cannot say what a future customer will be worth. It
can only say what past cohorts were worth inside the observed window. The flat band is
still a strong finding. But it is a description, not a forecast.

The RFM segments are a judgement call. Their boundaries use recency score plus order
count. The counts reconcile exactly. The boundaries themselves are my choice. Another
analyst could draw them differently. The frequency score is meaningless in this data. I
documented why instead of using it anyway. Segment names describe when people bought
once. They are not a loyalty ladder.

Two bases run through the written notes. Phase A, B, and C notes use as-loaded figures.
The README, executive summary, and one-pager use restated figures. Each document states
its basis. A reader who mixes the two bases will see small differences. For example,
at-risk repeat buyers are 617 as loaded and 611 restated. Both numbers are correct on
their own basis. This document labels the basis wherever it matters.

Some questions were left open on purpose. I did not test whether product weight drives
the electronics freight problem. I did not load payments or reviews. So there is no
payment-method analysis. There is no review-score analysis. I did not rank sellers. The
seller dimension is loaded but not analysed. Acquisition cost by state is not in the
data. So the geography recommendation names the test to run. It does not claim the
answer.

The loader reads only the columns the star needs. Extra Olist columns are ignored. Zip
code prefixes are not loaded. Delivery timestamps are not loaded. So delivery-time
analysis is not possible from the star schema as built. The raw orders file still holds
those columns. A future step could load them.

The check suite pins this exact dataset. Exact-number checks fail on different data by
design. That is right for verification. It also means the scripts are not a general
product. Reusing this project on another marketplace means updating the expected values.
The SQL logic itself is portable. The schema comment notes PostgreSQL needs type tweaks.

Finally, the freight saving is an estimate. Roughly BRL 350,000 is the size of the gap
between 16.64% and about 14% freight share. It is not a guaranteed saving. Delivery
pricing changes can change buying behaviour. The data cannot prove the response. It can
only size the leak.

## 13. File structure

Every file and folder in the project, one line each. Files marked local only are build
inputs or databases. They are not in the GitHub repo. Everything else is in the repo.

```text
f1-ecommerce-revenue-cohort-churn/
├── .gitignore — excludes databases and Python cache files
├── DOCUMENTATION.md — this full project documentation
├── LICENSE — my copyright terms for this repo
├── PLAN.md — phases, questions, and deadlines for the build
├── README.md — the public summary and headline numbers
├── requirements.txt — pinned Python packages
├── analysis/ — the 12 written finding notes
│   ├── clean_trend_2017_2018.md — clean trend and stub decisions
│   ├── cohort_definitions.md — locked cohort and churn definitions
│   ├── cohort_lifetime_value.md — flat lifetime value findings
│   ├── executive_summary.md — final two-page summary, restated
│   ├── executive_summary_skeleton.md — earlier summary skeleton
│   ├── freight_by_category_findings.md — freight leak by category
│   ├── nov2016_gap_check.md — proof the gap is in the source
│   ├── order_status_restatement.md — restated headline table
│   ├── recommendations.md — the three margin moves
│   ├── revenue_leak_notes.md — first revenue leak findings
│   ├── rfm_churn.md — RFM segments and churn findings
│   └── validation_notes.md — three-way reconciliation table
├── data/ — dataset note and local data folders
│   ├── README.md — source, licence note, and load counts
│   ├── processed/ — built database folder, local only
│   │   └── f1.db — analysis star schema, local only
│   └── raw/ — downloaded Olist CSVs, local only
│       ├── olist_customers_dataset.csv — 99,441 customer rows
│       ├── olist_order_items_dataset.csv — 112,650 item rows
│       ├── olist_orders_dataset.csv — 99,441 order rows
│       ├── olist_products_dataset.csv — 32,951 product rows
│       └── olist_sellers_dataset.csv — 3,095 seller rows
├── docs/ — architecture, one-pager text, publish record
│   ├── architecture.mmd — pipeline diagram source
│   ├── architecture_notes.md — diagram notes and render command
│   ├── mmdc-config.json — diagram render settings
│   ├── one_pager.md — one-pager text, restated basis
│   └── publish_checklist.md — publish record and locked numbers
├── outputs/ — rendered previews and the one-pager PDF
│   ├── architecture_diagram.png — rendered pipeline diagram
│   ├── one_pager.pdf — one-page summary PDF, A4
│   ├── page1_overview.png — dashboard page 1 preview
│   ├── page2_revenue_leak.png — dashboard page 2 preview
│   ├── page3_cohorts_churn.png — dashboard page 3 preview
│   ├── preview_freight_by_category.png — freight chart preview
│   ├── preview_monthly_revenue.png — monthly trend preview
│   ├── preview_revenue_by_category.png — category chart preview
│   └── preview_revenue_by_state.png — state chart preview
├── powerbi/ — dashboard model, measures, and guides
│   ├── README.md — model summary and file list
│   ├── build-guide.md — import, relationships, pages, publish
│   ├── build_model.py — builds model DB and verified values
│   ├── f1_powerbi.db — model database, local only
│   ├── measures.dax — 13 DAX measure definitions
│   ├── page-layouts.md — exact layout for the three pages
│   ├── publish-guide.md — publish steps and 16-row checklist
│   └── verified_measures.json — 22 verified measure values
├── sql/ — schema plus 16 numbered queries
│   ├── schema.sql — star schema definition
│   ├── 01_cohort_sizes.sql — new customers per cohort month
│   ├── 02_retention_matrix.sql — retention matrix shape
│   ├── 03_monthly_revenue_trend.sql — monthly trend, as loaded
│   ├── 04_revenue_by_category.sql — category revenue ranking
│   ├── 05_revenue_by_state.sql — state revenue ranking
│   ├── 06_freight_burden.sql — freight bands by share of price
│   ├── 07_price_distribution.sql — item price bands
│   ├── 08_freight_by_category.sql — freight burden by category
│   ├── 09_cohort_lifetime_value.sql — lifetime value per cohort
│   ├── 10_rfm_segments.sql — RFM scores and nine segments
│   ├── 11_churn_analysis.sql — churn, at-risk, sensitivity
│   ├── 12_validation_reconciliation.sql — independent re-derivations
│   ├── 13_cohort_ltv_recheck.sql — cohort LTV a second way
│   ├── 14_order_status_restatement.sql — restated headlines
│   ├── 15_nov2016_gap_check.sql — November 2016 gap proof
│   └── 16_clean_trend_2017_2018.sql — clean 20-month trend
└── src/ — loader, downloader, renders, and checks
    ├── build_one_pager.py — builds the one-pager PDF
    ├── check_architecture.py — 62 diagram claim checks
    ├── check_clean_trend.py — 25 clean trend checks
    ├── check_dashboard_pages.py — 29 page preview checks
    ├── check_executive_summary.py — 110 summary checks
    ├── check_ltv_recheck.py — 13 cohort LTV checks
    ├── check_nov2016_gap.py — 26 gap checks
    ├── check_one_pager.py — 46 one-pager checks
    ├── check_order_status.py — 36 restatement checks
    ├── check_phase_e_publish.py — 70 publish pack checks
    ├── check_phase_f_polish.py — 72 README polish checks
    ├── check_powerbi_model.py — 34 model checks
    ├── check_rfm.py — 30 RFM and churn checks
    ├── download_olist.py — header-checked Olist downloader
    ├── ingest.py — CSV loader with counted rejections
    ├── render_dashboard_pages.py — draws the three page previews
    ├── render_powerbi_previews.py — draws the four chart previews
    ├── run_checks.py — runs all 564 checks in order
    └── validate_headlines.py — 11 three-way headline checks
```

That is the whole project. Real Olist data in. A verified star schema in the middle.
Sixteen SQL answers, 564 checks, a Power BI model, and three decisions out.
