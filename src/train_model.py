import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score

conn = sqlite3.connect("database/telco.db")
df = pd.read_sql("SELECT * FROM customers", conn)
conn.close()

model_df = df.drop(columns=['customerID'])
cat_cols = model_df.select_dtypes(include='object').columns

le = LabelEncoder()
for col in cat_cols:
    model_df[col] = le.fit_transform(model_df[col])

X = model_df.drop(columns=['Churn'])
y = model_df['Churn']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
print(classification_report(y_test, y_pred))
print("AUC:", roc_auc_score(y_test, clf.predict_proba(X_test)[:, 1]))

importance = pd.Series(clf.coef_[0], index=X.columns).sort_values(key=abs, ascending=False)
print("Top churn drivers:")
print(importance.head(10))