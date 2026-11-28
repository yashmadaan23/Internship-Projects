# SCT_DS_4

## Business Insights Report & Exploratory Data Analysis (EDA)

This project performs Exploratory Data Analysis (EDA) on a marketing campaign dataset to identify campaign performance, marketing channel effectiveness, customer segments, regional trends, and overall Return on Investment (ROI).

The analysis focuses on understanding **why certain marketing channels and segments perform better** and provides business recommendations based on the findings.

---

## 📌 Project Objective

The main objectives of this project are:

- Clean and prepare the marketing campaign dataset.
- Perform Exploratory Data Analysis (EDA).
- Calculate important marketing performance metrics.
- Analyze ROI across different marketing channels.
- Compare campaign types, regions, and target audiences.
- Analyze the marketing campaign funnel.
- Identify high-performing and low-performing areas.
- Provide business recommendations based on the analysis.

---

## 📂 Dataset

The dataset contains **1,005 records and 12 columns** related to marketing campaigns.

### Dataset Columns

- `Campaign_ID` – Unique campaign identifier
- `Campaign_Date` – Date of the campaign
- `Marketing_Channel` – Marketing channel used
- `Region` – Target geographical region
- `Campaign_Type` – Type of marketing campaign
- `Target_Audience` – Target customer age group
- `Impressions` – Number of times the campaign was displayed
- `Clicks` – Number of clicks generated
- `Leads` – Number of leads generated
- `Conversions` – Number of conversions
- `Marketing_Spend_USD` – Marketing expenditure
- `Revenue_USD` – Revenue generated

---

## 🛠️ Tools & Technologies

- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Exploratory Data Analysis (EDA)

---

## 🧹 Data Cleaning

The dataset was checked for:

- Missing values
- Duplicate records
- Data types
- Statistical summary
- Date formatting

Initially, the dataset contained missing values in:

- Clicks
- Conversions
- Marketing Spend

These missing values were handled using appropriate median-based imputation.

The `Campaign_Date` column was converted into a proper datetime format.

Duplicate records were also identified and reviewed during the cleaning process.

After cleaning, the dataset contained **no missing values** in the analyzed columns.

---

## 📊 Key Marketing Metrics

The following performance metrics were calculated:

### Click-Through Rate (CTR)

CTR measures the percentage of impressions that resulted in clicks.

### Lead Rate

Lead Rate measures the percentage of clicks that generated leads.

### Conversion Rate

Conversion Rate measures the percentage of leads that resulted in conversions.

### ROI

ROI was calculated to compare the revenue generated with the marketing investment.

---

## 📈 Marketing Channel Analysis

The analysis shows significant differences in ROI across marketing channels.

### Key Findings

- **Email Marketing** generated the highest ROI at approximately **368.79%**.
- **SEO** generated approximately **201.00% ROI**.
- **PPC** generated approximately **126.95% ROI**.
- **Social Media** generated approximately **93.84% ROI**.
- **Influencer Marketing** generated approximately **63.03% ROI**.
- **TV Advertising** showed a negative ROI of approximately **-8.86%**.

### Business Insight

Email Marketing and SEO are the strongest-performing channels in terms of ROI, while TV Advertising requires performance review and optimization.

---

## 🎯 Campaign Type Analysis

ROI by campaign type was analyzed to understand which campaign objectives generate better returns.

| Campaign Type | ROI |
|---|---:|
| Awareness | 154.68% |
| Consideration | 162.12% |
| Conversion | 160.45% |
| Retention | 140.16% |

### Business Insight

Consideration and Conversion campaigns provide strong ROI, while Retention campaigns have comparatively lower ROI in this dataset.

---

## 🌎 Regional Analysis

ROI was compared across different regions.

| Region | ROI |
|---|---:|
| Latin America | 173.61% |
| North America | 157.25% |
| Asia Pacific | 149.31% |
| Europe | 142.70% |

### Business Insight

Latin America has the highest ROI among the analyzed regions, while Europe has the lowest ROI.

---

## 👥 Target Audience Analysis

ROI was also analyzed across target audience groups.

| Target Audience | ROI |
|---|---:|
| 18–24 | 174.47% |
| 55+ | 159.85% |
| 25–34 | 158.66% |
| 45–54 | 152.20% |
| 35–44 | 134.26% |

### Business Insight

The **18–24 audience** generated the highest ROI, while the **35–44 audience** generated the lowest ROI among the analyzed groups.

---

## 🔄 Marketing Funnel Analysis

The marketing funnel was analyzed from impressions to conversions.

| Funnel Stage | Count |
|---|---:|
| Impressions | 29,975,479 |
| Clicks | 1,229,950 |
| Leads | 291,604 |
| Conversions | 36,423 |

### Funnel Insight

The largest drop occurs between **Impressions and Clicks**, indicating an opportunity to improve campaign engagement and Click-Through Rate.

Further optimization of landing pages, messaging, targeting, and calls-to-action could help improve movement through the funnel.

---

## 💡 Business Recommendations

Based on the EDA findings:

1. **Increase focus on Email Marketing** because it generated the highest ROI.
2. **Continue optimizing SEO campaigns** because SEO also demonstrated strong returns.
3. **Review TV Advertising performance** because it produced negative ROI.
4. **Optimize PPC and Social Media campaigns** to improve their overall returns.
5. **Prioritize high-performing target audiences**, especially the 18–24 segment.
6. **Explore opportunities in Latin America**, which showed the highest regional ROI.
7. Improve the **Impressions-to-Clicks stage** of the marketing funnel by improving campaign creatives, messaging, targeting, and calls-to-action.
8. Use ROI-driven decision-making when allocating future marketing budgets.

---

## 📌 Conclusion

The EDA provides useful insights into marketing campaign performance across channels, campaign types, regions, target audiences, and the marketing funnel.

The results indicate that **Email Marketing and SEO are the strongest-performing channels**, while TV Advertising requires further performance evaluation. Latin America and the 18–24 target audience also show strong ROI performance.

Overall, the analysis supports a **data-driven and ROI-focused marketing strategy** for improving campaign effectiveness and budget allocation.

---

## 📁 Project Files

- `Task_4_Marketing_Campaign_Dataset.csv` – Marketing campaign dataset
- `Task_4_Marketing_Campaign.ipynb` – Complete Python EDA notebook
- `Business Insights Marketing Analytics Report.png` – Final business insights report

---

## 👨‍💻 Author

**Yash Madaan**

BCA Student | Data Analytics & Web Development Learner

---

## 🏢 Internship Task

**SkillCraft Technology – Task 4**

Business Insights Report (EDA) on Marketing Campaign Dataset
