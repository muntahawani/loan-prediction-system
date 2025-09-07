import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Magic command to show plots in VS Code (if using .py file)

# Load data
train = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")

# Check the first 5 rows
print("Training Data:")
print(train.head())

print("\nTest Data:")
print(test.head())

# UNIVARIATE ANALYSIS (Single-variable distributions)
# Histogram of ApplicantIncome (Numeric)

# Create figure
plt.figure(figsize=(10, 6))  # (Width, Height) in inches

# Plot histogram
sns.histplot(data=train, x='ApplicantIncome', bins=30, kde=True, color= 'green', linewidth=1,      # Border thickness
edgecolor='black' )

# 'bins' controls how many bars, 'kde' adds a smooth line

# Add labels
plt.title("Distribution of Applicant Income")
plt.xlabel("Income (USD)")
plt.ylabel("Number of Applicants")

# Show plot
plt.show()

# Bar Chart of Gender (Categorical)
plt.figure(figsize=(6, 4))  # Set plot size

sns.countplot(data =train, x='Gender', palette='pastel')
plt.title('Applicant by Gender')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.show()

# BIVARIATE ANALYSIS (Two-variable relationships)
# Boxplot: Income vs. Loan_Status
plt.figure(figsize=(10, 6))

# Create the boxplot with proper hue
sns.boxplot(
    data=train,
    x='Loan_Status',          # Grouping variable
    y='ApplicantIncome',      # Numeric variable
    hue='Loan_Status',        # Color by loan status
    palette={'Y': 'limegreen', 'N': 'tomato'},  # Custom colors
    showfliers=False,         # Hide outliers for cleaner view
    width=0.5                 # Adjust box width
)

# Add titles and labels
plt.title("Applicant Income Distribution by Loan Approval Status", pad=20, fontsize=14)
plt.xlabel("Loan Approval Decision", labelpad=10)
plt.ylabel("Monthly Income (USD)", labelpad=10)
plt.xticks([0, 1], ['Approved (Y)', 'Denied (N)'])  # Custom x-tick labels

# Improve grid and layout
plt.grid(axis='y', alpha=0.3)
sns.despine()  # Remove top/right borders
plt.tight_layout()
plt.show()

# Boxplot: Income vs. Loan_Status, stratified by Credit_History
plt.figure(figsize=(12,6))
sns.boxplot(
    data=train,
    x='Credit_History',  # 0=Bad, 1=Good
    y='ApplicantIncome',
    hue='Loan_Status',    # Y/N
    palette={'Y':'limegreen', 'N':'tomato'},
    showfliers=False
)
plt.title("Income vs. Approval (Stratified by Credit History)")
plt.xlabel("Credit History (0=Bad, 1=Good)")
plt.ylabel("Income (USD)")
plt.legend(title='Approved?')
plt.show()

# Scatterplot: Income vs. LoanAmount, colored by Loan_Status
sns.lmplot(
    data=train,
    x='ApplicantIncome',
    y='LoanAmount',
    hue='Loan_Status',
    col='Credit_History',
    markers=['x', 'o'],
    height=5,
    aspect=1.2,
    scatter_kws={'alpha':0.6},
    line_kws={'color':'gray'},
    ##facet_kws={'despine':False}  # Cleaner layout
).fig.suptitle("Income vs. Loan Amount by Credit History")
plt.tight_layout()
plt.show()

# Categorical vs. Target (Example for Education)
plt.figure(figsize=(8,4))
sns.countplot(data=train, x='Education', hue='Loan_Status', palette='pastel')
plt.title("Loan Approval by Education Level")
plt.show()

