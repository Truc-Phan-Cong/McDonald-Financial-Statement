# McDonald's Financial Statement Analysis

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Excel](https://img.shields.io/badge/Excel-Data%20Analysis-green)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)
![Statsmodels](https://img.shields.io/badge/Statsmodels-Statistical%20Analysis-lightgrey)

## Overview

This project analyzes McDonald's financial performance and financial structure from **2002 to 2022** using Excel and Python.

The analysis focuses on how changes in profitability, financial structure, growth, and valuation evolved over time. Rather than treating individual financial metrics in isolation, the project examines relationships between financial indicators and uses statistical analysis to explore whether changes in earnings growth and operating performance are associated with changes in market valuation.

The project combines:

- **Excel** for data preparation, financial ratio calculations, sorting, and exploratory visualization
- **Python** for data analysis, correlation analysis, regression, outlier detection, and visualization
- **Pandas** for data manipulation
- **Matplotlib** for statistical visualization
- **Statsmodels** for Ordinary Least Squares (OLS) regression

---

## Research Questions

The analysis is structured around several economic and financial questions:

1. How did McDonald's financial structure change between 2002 and 2022?
2. How did profitability and operating margins evolve over time?
3. How did McDonald's valuation multiples change across different periods?
4. Are earnings growth and market capitalization growth positively associated?
5. Is operating margin associated with McDonald's P/E valuation multiple?
6. What major changes or unusual observations appear in the financial data?

---

## Dataset

The dataset contains annual financial information for McDonald's from **2002–2022**.

### Original Variables

| Variable | Description |
|---|---|
| Year | Fiscal year |
| Market Cap ($B) | Market capitalization in billions of USD |
| Revenue ($B) | Annual revenue |
| Earnings ($B) | Annual earnings |
| P/E Ratio | Price-to-earnings valuation multiple |
| P/S Ratio | Price-to-sales valuation multiple |
| P/B Ratio | Price-to-book valuation multiple |
| Operating Margin (%) | Operating income as a percentage of revenue |
| EPS ($) | Earnings per share |
| Shares Outstanding ($B) | Shares outstanding |
| Cash on Hand ($B) | Cash holdings |
| Dividend Yield (%) | Dividend yield |
| Dividend ($) | Stock-split-adjusted dividend |
| Net Assets ($B) | Total assets minus total liabilities |
| Total Assets ($B) | Total assets |
| Total Debt ($B) | Total debt |
| Total Liabilities ($B) | Total liabilities |

---

## Data Preparation

Initial data preparation was performed in Excel.

The main preparation steps included:

- Converting imported financial values into numeric formats
- Preserving decimal precision
- Checking for missing values
- Checking for duplicate observations
- Ordering observations chronologically
- Calculating year-over-year growth rates
- Constructing financial ratios
- Formatting percentage-based measures appropriately
- Reviewing potential outliers and unusual observations

### Derived Variables

Several variables were calculated to support the analysis:

- Revenue Growth
- Earnings Growth
- EPS Growth
- Market Capitalization Growth
- Asset Growth
- Debt Growth
- Net Margin
- Debt Ratio
- Liability Ratio
- Cash-to-Assets Ratio

For example:

**Revenue Growth**

$$
Revenue\ Growth_t =
\frac{Revenue_t - Revenue_{t-1}}
{Revenue_{t-1}}
$$

**Earnings Growth**

$$
Earnings\ Growth_t =
\frac{Earnings_t - Earnings_{t-1}}
{Earnings_{t-1}}
$$

**Net Margin**

$$
Net\ Margin =
\frac{Earnings}{Revenue}
$$

**Debt Ratio**

$$
Debt\ Ratio =
\frac{Total\ Debt}{Net\ Assets}
$$

**Liability Ratio**

$$
Liability\ Ratio =
\frac{Total\ Liabilities}{Net\ Assets}
$$

**Cash-to-Assets Ratio**

$$
Cash\ Ratio =
\frac{Cash\ on\ Hand}{Total\ Assets}
$$
---

# Exploratory Analysis

## 1. Financial Structure

The financial structure analysis compares:

- Debt Ratio
- Liability Ratio
- Cash-to-Assets Ratio

over time.

### Key Insight

McDonald's financial structure changed substantially over the sample period.

Debt and liability ratios increased considerably in the later years, indicating a major shift in the relationship between liabilities, debt, and the company's underlying asset base.

At the same time, the cash-to-assets ratio remained comparatively low, suggesting that cash represented a relatively small share of total assets.

This structural change is particularly important when interpreting later-period valuation and profitability metrics because financial leverage can affect both accounting performance and equity valuation.

---

## 2. Operating Margin

Operating margin increased substantially over the sample period, despite several periods of decline.

The data show a broad improvement from the early 2000s toward the late 2010s.

The strongest improvement occurred after the mid-2000s, with operating margin reaching substantially higher levels in the later part of the sample.

However, the series also shows periods of deterioration, demonstrating that profitability did not follow a perfectly upward trend.

### Economic Interpretation

A higher operating margin indicates that McDonald's generated more operating income per dollar of revenue.

From an economics perspective, this can reflect changes in:

- Operating efficiency
- Cost structure
- Pricing
- Revenue composition
- Business model characteristics

The trend therefore provides useful context for understanding changes in valuation multiples.

---

# Valuation Analysis

The project examines three major valuation multiples:

- **P/E (Price-to-Earnings)**
- **P/S (Price-to-Sales)**
- **P/B (Price-to-Book)**

### P/E Ratio

The P/E ratio remained positive throughout the sample and generally increased in the later years, although with substantial year-to-year variation.

Higher P/E values indicate that investors were willing to pay more for each dollar of earnings.

However, P/E should not be interpreted independently of earnings growth, profitability, interest rates, or broader market conditions.

---

### P/S Ratio

The P/S ratio displayed a relatively gradual upward trend compared with the P/E ratio.

Because the denominator is revenue rather than earnings, the P/S ratio is less directly affected by fluctuations in profitability.

This makes it useful as a complementary valuation measure.

---

### P/B Ratio

The P/B ratio becomes unusual in the later part of the sample.

The negative values are economically meaningful rather than simply being a formatting problem.

A negative book-value-related ratio can occur when **net assets/book equity becomes negative**.

Therefore, P/B should be interpreted cautiously in later years rather than treated as a conventional positive valuation multiple.

This is an important limitation of relying on book-value-based valuation measures for companies whose capital structure has changed substantially.

---

# Correlation Analysis

Python was used to examine relationships between:

- Revenue Growth
- Earnings Growth
- Market Cap Growth
- Net Margin
- Operating Margin
- P/E
- P/S
- P/B

### Selected Results

| Relationship | Correlation |
|---|---:|
| Revenue Growth ↔ Earnings Growth | 0.580 |
| Revenue Growth ↔ Market Cap Growth | 0.459 |
| Earnings Growth ↔ Market Cap Growth | 0.397 |
| Earnings Growth ↔ P/E | -0.354 |
| Operating Margin ↔ P/E | 0.294 |
| Operating Margin ↔ P/S | 0.825 |
| P/E ↔ P/S | 0.721 |
| P/S ↔ P/B | -0.737 |

### Interpretation

Revenue growth and earnings growth show a **moderate positive relationship**, which is economically intuitive: periods of stronger revenue growth were generally associated with stronger earnings growth.

Earnings growth also has a positive relationship with market capitalization growth, although the relationship is not especially strong.

The strong positive correlation between operating margin and P/S suggests that profitability and sales-based valuation moved together substantially during the sample period.

However, correlation does **not imply causation**. These relationships may reflect other factors affecting both variables.

---

# Regression Analysis

Two simple OLS regression models were estimated using `statsmodels`.

## Model 1 — Earnings Growth and Market Cap Growth

\[
MarketCapGrowth =
\beta_0 + \beta_1 EarningsGrowth + \epsilon
\]

### Results

- **R²:** 0.158
- **Coefficient:** 0.287
- **p-value:** 0.083
- **Observations:** 20

The coefficient on earnings growth is positive, indicating that years with higher earnings growth tended to be associated with higher market capitalization growth.

However, the p-value of approximately **0.083** means the relationship does not meet the conventional 5% statistical significance threshold.

Therefore, the result should be interpreted as **suggestive rather than conclusive**.

The relatively low R² also indicates that earnings growth alone explains only a limited portion of the variation in market capitalization growth.

### Economic Interpretation

Market capitalization reflects expectations about future cash flows, risk, interest rates, investor sentiment, and other factors in addition to current earnings.

Therefore, it is reasonable that a single accounting variable would not fully explain changes in market capitalization.

---

## Model 2 — Operating Margin and P/E

\[
PE =
\beta_0 + \beta_1 OperatingMargin + \epsilon
\]

### Results

- **R²:** 0.086
- **Coefficient:** 0.195
- **p-value:** 0.196
- **Observations:** 21

The coefficient is positive, suggesting that higher operating margins were associated with higher P/E ratios in the sample.

However, the p-value of **0.196** indicates that the relationship is not statistically significant at conventional significance levels.

The low R² also indicates that operating margin alone provides limited explanatory power for variation in P/E.

### Interpretation

This result reinforces an important financial economics concept:

> Valuation multiples are influenced by more than current profitability.

P/E can also reflect expected future growth, risk, interest rates, and investor expectations.

---

# Outlier Analysis

Potential outliers were examined using Python before interpreting the regression results.

The purpose was not to automatically remove unusual observations, but to determine whether extreme observations could materially affect the analysis.

This distinction is important because an unusual financial observation may represent a genuine economic event rather than an error in the dataset.

Therefore, observations were evaluated in the context of the broader financial trends rather than mechanically deleted.

---

# Key Findings

### 1. Financial structure changed substantially

McDonald's debt and liability ratios increased significantly during the later part of the sample.

This represents one of the most important structural changes in the dataset.

### 2. Operating profitability improved over the long run

Operating margin increased substantially from the early 2000s to the late 2010s, although the trend included several periods of decline.

### 3. Valuation changed over time

P/E and P/S ratios generally moved higher in the later part of the sample, indicating changes in how the market valued McDonald's earnings and sales.

### 4. Earnings growth and market capitalization growth moved together to some extent

The correlation between earnings growth and market capitalization growth was approximately **0.40**.

The OLS model also produced a positive coefficient, but the relationship was only marginally significant at the 10% level and was not statistically significant at the 5% level.

### 5. Profitability alone does not explain valuation

The relationship between operating margin and P/E was positive but statistically weak.

This suggests that valuation depends on a broader set of economic and financial factors rather than profitability alone.

### 6. Book-value-based valuation requires caution

The later-period P/B observations become difficult to interpret because of negative net assets.

This demonstrates why financial ratios should always be interpreted together with the underlying balance-sheet structure.

---

# Methodology

The project follows a two-stage workflow.

### Excel

Excel was primarily used for:

- Data preparation
- Financial calculations
- Ratio construction
- Percentage formatting
- Chronological organization
- Exploratory visualization

### Python

Python was used for:

```text
Data
  ↓
Pandas
  ↓
Exploratory Analysis
  ↓
Correlation Analysis
  ↓
Outlier Analysis
  ↓
OLS Regression
  ↓
Statistical Interpretation
