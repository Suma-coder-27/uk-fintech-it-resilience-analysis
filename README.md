# IT Investment and Operational Resilience in UK Financial Services

**A comparative study of technology budgeting and resilience disclosure in UK fintech firms vs traditional banks**

MSc FinTech dissertation, Coventry University London

📄 **Full dissertation:** [`document/dissertation_final.docx`](document/dissertation_final.docx)  
🐍 **Analysis code:** [`code/analysis.py`](code/analysis.py)

---

## 🔍 The Question

The UK's operational resilience rules (FCA and PRA, 2021) apply to traditional banks and fintechs alike. Do they publish comparable information about their **technology investment** and **operational resilience**? If not, why not?

**Comparison group (5 firms):**

| Traditional banks | Fintech firms |
|---|---|
| HSBC | Starling Bank |
| Barclays | Monzo |
| | Revolut |

## 📊 Key Findings

- **158 IT incidents and 803 hours of outages** were reported by UK banks and building societies between January 2023 and February 2025 (UK Parliament Treasury Committee, 2025).
- **Compensation is highly concentrated.** Barclays accounts for **91.3%** of the reported outage compensation, against an even share of 12.5%. The coefficient of variation is **2.55**.
- **Disclosure gap:** on a Disclosure Completeness Index I built, traditional banks scored **83%** of the possible points and fintechs scored **0%**. None of the three fintechs reports technology spend separately from total operating costs.
- **More disclosure does not mean fewer outages.** Disclosure levels did not map cleanly onto outage compensation, which fits behavioural explanations of IT investment better than a simple "spend more, fail less" model.
- **The main explanation is regulatory.** Only the traditional banks faced compellable scrutiny through the Treasury Committee inquiry.

**Recommendation:** apply similar disclosure scrutiny to licensed fintech firms, so the two groups can be compared on equal terms.

## 🛠️ Methods

| Step | Approach |
|---|---|
| Research design | Comparative case study, pragmatist philosophy (Research Onion, Saunders et al., 2023) |
| Data | Secondary only: company results, Treasury Committee 2025 inquiry, FCA/PRA policy statements, academic literature |
| Descriptive statistics | **Python**: total, mean, median, max, min, share of total compensation |
| Concentration measure | Coefficient of variation |
| Disclosure Completeness Index | 3 binary criteria per firm (score 0–3) |
| Qualitative analysis | Thematic coding of evidence for all five firms |
| Visualisation | Bar charts of compensation, disclosure scores and theme frequencies |

## 🧰 Tools & Skills

`Python` · `pandas` · `matplotlib` · Descriptive statistics · Financial data analysis · Thematic analysis · Regulatory research (FCA / PRA operational resilience)

## 📁 Repository Structure

```
├── README.md
├── code/
│   ├── analysis.py                     ← full analysis (Appendix A)
│   ├── requirements.txt                ← pandas, matplotlib
│   ├── output.txt                      ← printed results
│   └── outage_compensation_chart.png   ← chart created by the script
└── document/
    └── dissertation_final.docx         ← full dissertation
```

## ▶️ Run the Analysis

```bash
cd code
pip install -r requirements.txt
python analysis.py
```

This prints the descriptive statistics, the coefficient of variation, the disclosure index and the theme counts, and saves `outage_compensation_chart.png`.

![IT Outage Compensation by Institution](code/outage_compensation_chart.png)

## ⚠️ Limitations

- Secondary data only; no interviews or surveys
- Small comparison group (2 banks, 3 fintechs)
- The disclosure index criteria were defined after the disclosure gap was observed, so the index summarises the gap rather than independently testing it
- Too few matched data points for correlation or regression analysis
- Thematic coding was done by a single coder

## 📚 Main Sources

- UK Parliament Treasury Committee (2025), inquiry into IT failures at major banks and building societies
- Financial Conduct Authority (2021) and Prudential Regulation Authority (2021), PS6/21: operational resilience policy
- HSBC and Barclays results announcements and written evidence
- Gordon & Loeb (2002), *The economics of information security investment*

Full reference list in the dissertation.
