import pandas as pd
import random
from datetime import datetime, timedelta

# Generate daily dates for 3 years
start = datetime(2023, 1, 1)
end   = datetime(2025, 12, 31)
dates = pd.date_range(start, end, freq="D")

regions = ["North America", "Europe", "Asia"]
categories = ["Software", "Hardware"]

rows = []
for d in dates:
    revenue = round(random.uniform(1000, 5000), 2)
    cogs    = round(revenue * random.uniform(0.4, 0.7), 2)
    gross   = round(revenue - cogs, 2)
    op_exp  = round(random.uniform(200, 800), 2)
    net     = round(gross - op_exp, 2)

    rows.append([
        d.strftime("%Y-%m-%d"),
        revenue,
        cogs,
        gross,
        op_exp,
        net,
        random.choice(regions),
        random.choice(categories),
    ])

df = pd.DataFrame(
    rows,
    columns=[
        "Date","Revenue","COGS","Gross Profit",
        "Operating Expenses","Net Profit",
        "Region","Category"
    ]
)

df.to_csv("financial_3yrs_daily.csv", index=False)
print("CSV generated: financial_3yrs_daily.csv")
