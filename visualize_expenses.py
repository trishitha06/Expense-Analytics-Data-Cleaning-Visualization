
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read category summary
df = pd.read_csv("category_summary.csv")

# Step 2: Extract categories and expense totals
categories = df["Category"]
amounts = df["Total_Expense"]

# Step 3: Create the bar chart
plt.figure(figsize=(9, 6))

bars = plt.bar(
    categories,
    amounts,
    width=0.5,
    edgecolor="black"
)

# Step 4: Add chart title and axis labels
plt.title(
    "College Club - Category-wise Expense Analysis",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Expense Category", fontsize=12)
plt.ylabel("Total Expense (Rs.)", fontsize=12)

# Step 5: Display amount values above each bar
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"Rs. {height:.0f}",
        ha="center",
        va="bottom",
        fontsize=10
    )

# Step 6: Add grid lines
plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

# Keep grid lines behind the bars
plt.gca().set_axisbelow(True)

# Step 7: Adjust chart layout
plt.tight_layout()

# Step 8: Save the chart
plt.savefig(
    "category_totals.png",
    dpi=300,
    bbox_inches="tight"
)

# Step 9: Display the chart
plt.show()

print("Bar chart generated successfully!")
print("Saved as category_totals.png")
