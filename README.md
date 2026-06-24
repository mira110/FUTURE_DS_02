📊 Customer Retention & Churn Analysis
Task 2 — Data Science & Analytics Internship
Organization: Future Interns
Track: Data Science & Analytics (DS)

🎯 Objective
Analyze 7,032 customer records to identify churn patterns, at-risk segments, and provide actionable retention strategies for a subscription-based business.

📁 Project Structure
FUTURE_DS_02/
├── data/ # Dataset used
├── scripts/ # Python analysis scripts
│ ├── 01_data_cleaning.py
│ ├── 02_churn_analysis.py
│ ├── 03_retention_clv.py
│ ├── 04_drivers_risk.py
│ └── 05_executive_dashboard.py
├── output/
│ ├── charts/ # 8 Visualizations + 1 Dashboard
│ └── report.md # Full written report
├── requirements.txt
└── README.md

---

## 📊 Key Findings
| Metric | Value |
|--------|-------|
| Overall Churn Rate | 26.6% |
| Avg Customer Lifetime | 32.4 months |
| Highest Risk Segment | Month-to-month + Electronic Check |
| Revenue at Risk | High (Early churn of premium users) |

**Critical Insights:**
- 🔴 **50% of churned customers leave within 6 months**
- 🔴 **Month-to-month contracts churn at 43%** vs 2.8% for 2-year
- 🟠 **Electronic check payment = 45% churn** vs 15% for credit card
- 🟢 **Add-on services reduce churn by up to 50%**

---

## 🖼️ Executive Dashboard
![Executive Dashboard](output/charts/00_executive_dashboard.png)

---

## 🛠️ Tools & Methods
- **Python** (Pandas, NumPy, Matplotlib, Scikit-learn)
- **Methods:** Descriptive analysis, Cohort retention, Random Forest feature importance, Risk scoring

---

## 💡 Top Recommendations
1. **Fix the first 90 days** — Structured onboarding to stop early churn.
2. **Incentivize annual contracts** — 15-20% discount for M2M conversions.
3. **Push Auto-Pay & Add-ons** — Bundle security/tech support to increase stickiness.

---

## 👤 Author
MIRACLIN K  
Data Science & Analytics Intern — Future Interns  

*Completed as part of the Future Interns Data Science & Analytics Internship Program.*