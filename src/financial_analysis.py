import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "../Dataset/McDonalds_Financial_Statements.csv"
)

df = df.sort_values("Year").reset_index(drop=True)

df["Net_Margin"] = (
    df["Earnings ($B)"] /
    df["Revenue ($B)"]
)

df["Debt_Ratio"] = (
    df["Total debt ($B)"] /
    df["Total assets ($B)"]
)

df["Liability_Ratio"] = (
    df["Total liabilities ($B)"] /
    df["Total assets ($B)"]
)

df["Revenue_Growth"] = (
    df["Revenue ($B)"].pct_change()
)

df["Earnings_Growth"] = (
    df["Earnings ($B)"].pct_change()
)

df["Market_Cap_Growth"] = (
    df["Market cap ($B)"].pct_change()
)

variables = [
    "Revenue_Growth",
    "Earnings_Growth",
    "Market_Cap_Growth",
    "Net_Margin",
    "Operating_Margin",
    "PE",
    "PS",
    "PB"
]

df = df.rename(columns={
    "P/E ratio": "PE",
    "P/S ratio": "PS",
    "P/B ratio": "PB",
    "Operating Margin (%)": "Operating_Margin"
})

corr = df[variables].corr()
print(corr)

plt.figure(figsize=(8, 6))

plt.scatter(
    df["Earnings_Growth"],
    df["Market_Cap_Growth"]
)

plt.xlabel("Earnings Growth")
plt.ylabel("Market Cap Growth")
plt.title(
    "Earnings Growth vs. Market Cap Growth"
)

plt.tight_layout()
plt.savefig(
    "../outputs/figures/earnings_vs_market_cap_growth.png",
    dpi=300
)

plt.show()


plt.figure(figsize=(8, 6))

plt.scatter(
    df["Operating_Margin"],
    df["PE"]
)

plt.xlabel("Operating Margin (%)")
plt.ylabel("P/E Ratio")
plt.title(
    "Operating Margin vs. P/E Ratio"
)

plt.tight_layout()
plt.savefig(
    "../outputs/figures/margin_vs_pe.png",
    dpi=300
)

plt.show()


import statsmodels.api as sm

X = df["Earnings_Growth"]
y = df["Market_Cap_Growth"]

X = sm.add_constant(X)

model = sm.OLS(y, X, missing="drop").fit()

print(model.summary())


X = df["Operating_Margin"]
y = df["PE"]

X = sm.add_constant(X)

model = sm.OLS(y, X, missing="drop").fit()

print(model.summary())


df[
    [
        "Year",
        "Earnings_Growth",
        "Market_Cap_Growth",
        "PE"
    ]
].sort_values(
    "Market_Cap_Growth"
)

df[
    [
        "Year",
        "Earnings_Growth",
        "Market_Cap_Growth",
        "PE"
    ]
].sort_values(
    "Earnings_Growth"
)

q1 = df["Earnings_Growth"].quantile(0.05)
q99 = df["Earnings_Growth"].quantile(0.95)

df_robust = df[
    df["Earnings_Growth"].between(q1, q99)
].copy()

X = df_robust["Earnings_Growth"]
y = df_robust["Market_Cap_Growth"]

X = sm.add_constant(X)

robust_model = sm.OLS(
    y,
    X,
    missing="drop"
).fit()

print(robust_model.summary())

