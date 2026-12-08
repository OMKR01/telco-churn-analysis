import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

conn = sqlite3.connect("database/telco.db")
df = pd.read_sql("SELECT * FROM customers", conn)
conn.close()

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
sns.histplot(data=df, x='tenure', hue='Churn', multiple='stack', ax=axes[0])
axes[0].set_title('Tenure Distribution by Churn')
sns.boxplot(data=df, x='Churn', y='MonthlyCharges', ax=axes[1])
axes[1].set_title('Monthly Charges by Churn')
plt.tight_layout()
plt.savefig('images/eda_tenure_charges.png', dpi=150)
plt.show()

contract_churn = df.groupby('Contract')['Churn'].mean().sort_values(ascending=False)
contract_churn.plot(kind='bar', title='Churn Rate by Contract Type', ylabel='Churn Rate')
plt.tight_layout()
plt.savefig('images/churn_by_contract.png', dpi=150)
plt.show()

print("EDA complete. Charts saved to /images.")