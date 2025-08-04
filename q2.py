
print(df.isnull().sum())
print(df['Purchased'].value_counts())

import seaborn as sns
import matplotlib.pyplot as plt

# Age vs Purchased
sns.boxplot(x='Purchased', y='Age', data=df)
plt.title("Age vs Purchased")
plt.show()

# Salary vs Purchased
sns.boxplot(x='Purchased', y='EstimatedSalary', data=df)
plt.title("Estimated Salary vs Purchased")
plt.show()

# Scatter plot for both
sns.scatterplot(x='Age', y='EstimatedSalary', hue='Purchased', data=df)
plt.title("Age vs Salary Colored by Purchased")
plt.show()
