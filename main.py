# Import required library
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------
# 1. Load the dataset
# --------------------------------------------

# Read the CSV file (make sure the file is in the same folder)
df = pd.read_csv("greendestination (1).csv")

# Display first 5 rows to understand the data
print(df.head())

# --------------------------------------------
# 2. Calculate Attrition Rate
# --------------------------------------------

# Total number of employees
total_employees = df.shape[0]

# Number of employees who left the company
employees_left = df[df['Attrition'] == 'Yes'].shape[0]

# Attrition rate calculation
attrition_rate = (employees_left / total_employees) * 100

# Print attrition rate
print(f"\nAttrition Rate: {attrition_rate:.2f}%")

# --------------------------------------------
# 3. Age vs Attrition
# --------------------------------------------

# Calculate average age for employees who stayed and who left
age_analysis = df.groupby('Attrition')['Age'].mean()

print("\nAverage Age by Attrition:")
print(age_analysis)

# --------------------------------------------
# 4. Years at Company vs Attrition
# --------------------------------------------

# Calculate average years at company by attrition
years_analysis = df.groupby('Attrition')['YearsAtCompany'].mean()

print("\nAverage Years at Company by Attrition:")
print(years_analysis)

# --------------------------------------------
# 5. Monthly Income vs Attrition
# --------------------------------------------

# Calculate average monthly income by attrition
income_analysis = df.groupby('Attrition')['MonthlyIncome'].mean()

print("\nAverage Monthly Income by Attrition:")
print(income_analysis)

# --------------------------------------------
# 6. Visual Analysis (Optional but useful)
# --------------------------------------------

# Attrition count bar chart
df['Attrition'].value_counts().plot(kind='bar', title='Employee Attrition Count')
plt.xlabel('Attrition')
plt.ylabel('Number of Employees')
plt.show()

# Boxplot: Age vs Attrition
df.boxplot(column='Age', by='Attrition')
plt.title('Age Distribution by Attrition')
plt.suptitle('')
plt.xlabel('Attrition')
plt.ylabel('Age')
plt.show()

# Boxplot: Monthly Income vs Attrition
df.boxplot(column='MonthlyIncome', by='Attrition')
plt.title('Monthly Income Distribution by Attrition')
plt.suptitle('')
plt.xlabel('Attrition')
plt.ylabel('Monthly Income')
plt.show()

# --------------------------------------------
# 7. Final Conclusion (Printed)
# --------------------------------------------

print("\nConclusion:")
print("Employees who left the company are generally younger,")
print("have fewer years at the company, and earn lower monthly income.")
print("This indicates that age, experience, and income influence attrition.")
