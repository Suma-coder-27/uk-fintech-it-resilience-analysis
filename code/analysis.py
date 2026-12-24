import pandas as pd
import matplotlib.pyplot as plt

# Section 1: Data
# Every figure below was individually checked against a real, named
# source earlier in the project (see Chapters 3 and 4 for full citations).
outage_data = pd.DataFrame({
    "Institution": ["Barclays", "Bank of Ireland", "NatWest", "HSBC",
                    "Lloyds", "Nationwide", "Santander", "AIB"],
    "Compensation_GBP": [12500000, 350000, 348000, 232697,
                         160000, 77452, 17000, 590]
})

disclosure_matrix = pd.DataFrame({
    "Company": ["HSBC", "Barclays", "Starling Bank", "Monzo", "Revolut"],
    "Firm_Type": ["Traditional Bank", "Traditional Bank", "Fintech", "Fintech",
                  "Fintech"],
    "Spend_Disclosed": [1, 0, 0, 0, 0],
    "Incident_Data_Disclosed": [1, 1, 0, 0, 0],
    "Compensation_Disclosed": [1, 1, 0, 0, 0],
})

# Section 2: Descriptive statistics
total = outage_data["Compensation_GBP"].sum()
mean = outage_data["Compensation_GBP"].mean()
median = outage_data["Compensation_GBP"].median()
std = outage_data["Compensation_GBP"].std()
print(f"Total: GBP {total:,.0f}")
print(f"Mean: GBP {mean:,.0f}")
print(f"Median: GBP {median:,.0f}")
print(f"Std dev: GBP {std:,.0f}")

# Section 3: Concentration analysis
# A correlation between technology spend and outages is not calculated
# here, because matched data exists for only one institution, and a
# correlation from that few points would not be statistically meaningful.
cv = std / mean
barclays_value = outage_data.loc[outage_data["Institution"] == "Barclays",
                                 "Compensation_GBP"].iloc[0]
barclays_share = barclays_value / total * 100
print(f"Coefficient of variation: {cv:.2f}")
print(f"Barclays share of total: {barclays_share:.1f}%")

# Section 4: Disclosure completeness index
# Each firm scores 1 or 0 on three criteria, scored manually against
# the verified sources, not calculated by a formula.
disclosure_matrix["Score"] = (disclosure_matrix["Spend_Disclosed"]
    + disclosure_matrix["Incident_Data_Disclosed"]
    + disclosure_matrix["Compensation_Disclosed"])
avg_by_type = disclosure_matrix.groupby("Firm_Type")["Score"].mean()
print(avg_by_type)

# Section 5: Thematic analysis of qualitative evidence
# Each row below is one piece of qualitative evidence, manually coded
# against a fixed set of themes defined before counting began.
themes = pd.DataFrame({
    "Company": ["Barclays", "Barclays", "Barclays", "HSBC", "HSBC",
                "Monzo", "Monzo", "Starling Bank", "Revolut",
                "Starling Bank", "Monzo", "Revolut"],
    "Theme": ["Legacy infrastructure", "Third-party dependency",
              "Regulatory-compelled disclosure", "Regulatory-compelled disclosure",
              "Voluntary financial disclosure", "Voluntary resilience disclosure",
              "Independent backup infrastructure", "Undisclosed incident cause",
              "Undisclosed incident cause", "Combined expense reporting only",
              "Combined expense reporting only", "Combined expense reporting only"]
})
theme_counts = themes["Theme"].value_counts()
print(theme_counts)

# Section 6: Chart
plot_df = outage_data.sort_values("Compensation_GBP", ascending=True)
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(plot_df["Institution"], plot_df["Compensation_GBP"], color="#1F3864")
ax.set_xlabel("Compensation Paid (GBP)")
ax.set_title("IT Outage Compensation by Institution")
for i, v in enumerate(plot_df["Compensation_GBP"]):
    ax.text(v, i, f"  £{v:,.0f}", va="center", fontsize=8)
plt.tight_layout()
plt.savefig("outage_compensation_chart.png", dpi=200)
