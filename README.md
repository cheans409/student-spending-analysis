# Can monthly income cover student living expenses?

Across 1,000 student records, median monthly spending across nine non-tuition categories was **$1,784**. Spending exceeded reported monthly income in **986 records (98.6%)**. Among those 986, the median gap was **$757.50**. For someone designing a student budget calculator, the treatment of financial aid makes a substantial difference to the answer.

## How much does the aid assumption matter?

| Resources available for the month | Records with a gap | Share of all 1,000 | Median gap among those with a gap |
| --- | ---: | ---: | ---: |
| Reported monthly income alone | 986 | 98.6% | $757.50 |
| Monthly income plus the entire listed aid amount | 705 | 70.5% | $455.00 |

The second scenario assumes the entire aid amount is additional to monthly income and available for living expenses that month. Under that assumption, **281 fewer records** show a gap. Of the 705 remaining gaps, **192 are $250 or less**. A budgeting tool could ask when aid arrives and how much is available after tuition before estimating a monthly shortfall.

## Where does the money go?

Housing averaged **$696.01** per record and food averaged **$252.64**. Together they accounted for **52.8%** of all spending across the nine categories. Technology (9.9%) and books and supplies (9.7%) were the next largest shares.

![Housing accounts for 38.8% of spending and food for 14.1%, followed by seven smaller categories.](results/spending-mix.png)

## Scope and interpretation

Each row in the [included CSV](data/transactions.csv) summarizes a student’s spending. The analysis follows the original notebook’s nine-category definition and excludes tuition, whose billing period is undocumented. A gap is spending minus available resources, counted only when positive. Category shares use total spending across the sample as the denominator.

The source file does not document sampling, geography, aid frequency, or whether income already includes aid. The results describe these records. A positive gap could be covered by savings or other support, so it cannot establish debt or financial hardship.

## Reproduce the findings

From the repository root, run:

```sh
python -m pip install pandas matplotlib
python analyze.py
```

The [analysis script](analyze.py) checks row IDs and spending inputs, calculates both scenarios, and rebuilds the chart and two tables. Inspect the [scenario counts](results/budget_scenarios.csv), [category breakdown](results/categories.csv), or [original exploratory notebook](notebooks/analysis.ipynb).
