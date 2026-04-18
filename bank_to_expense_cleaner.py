import pandas as pd

# ---------------------------
# 1. Load Dataset
# ---------------------------
df = pd.read_csv("data/credit_card_transactions-ibm_v2.csv")

print("Original Data:")
print(df.head())

# ---------------------------
# 2. Create Proper Date Column
# ---------------------------
df['Date'] = pd.to_datetime(
    df[['Year', 'Month', 'Day']]
)

# ---------------------------
# 3. Clean Amount Column
# ---------------------------
df['Amount'] = df['Amount'].replace('[\$,]', '', regex=True).astype(float)

# ---------------------------
# 4. Rename Columns
# ---------------------------
df.rename(columns={
    'Merchant Name': 'Merchant'
}, inplace=True)

# ---------------------------
# 5. Create Category using MCC (VERY IMPORTANT)
# ---------------------------

def categorize(mcc):
    mcc_map = {
        # Food
        5411: "Food", 5812: "Food", 5814: "Food", 5499: "Food",

        # Travel
        5541: "Travel", 5542: "Travel", 4111: "Travel", 4121: "Travel",

        # Bills
        4900: "Bills", 4814: "Bills", 4829: "Bills", 4899: "Bills",

        # Shopping
        5311: "Shopping", 5399: "Shopping", 5999: "Shopping",
        5732: "Shopping", 5651: "Shopping",

        # Entertainment
        7832: "Entertainment", 7922: "Entertainment"
    }

    return mcc_map.get(mcc, "Others")


df['Category'] = df['MCC'].apply(categorize)

# ---------------------------
# 6. Payment Method
# ---------------------------
df['Payment Method'] = df['Use Chip']

# ---------------------------
# 7. Remove Fraud Transactions
# ---------------------------
df = df[df['Is Fraud?'] == 'No']

# ---------------------------
# 8. Final Columns
# ---------------------------
df = df[['Date', 'Category', 'Amount', 'Payment Method', 'Merchant']]

# ---------------------------
# 9. Save Cleaned Dataset
# ---------------------------
df.to_csv("data/cleaned_expenses.csv", index=False)

print("\nCleaned Data:")
print(df.head())
print("\nData cleaned successfully!")