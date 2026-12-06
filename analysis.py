import pandas as pd 
df = pd.read_csv('customer_shopping_behavior.csv')

# print(df.head())
# print(df.info())
# print(df.describe(include='all'))
# print(df.isnull().sum())

# calculating medain for each category
df['Review Rating'] = df['Review Rating'].fillna(df.groupby('Category')['Review Rating'].transform('median'))
# print(df['Review Rating'].isnull().sum())

#to lower case
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df= df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})

# print(df.columns)

# new column called age group
labels = ['Young Adult','Adult','Middle-Aged','Senior']
df['age_group'] = pd.qcut(df['age'],q=4,labels=labels)
# print(df[['age','age_group']].head(10))

# create colum purchase_frequency_days
frequency_mapping = {
    'Fortnightly':14,
    'Weekly':7,
    'Monthly':30,
    'Quarterly':90,
    'Bi-weekly':14,
    'Anually':365,
    'Every 3 Months':90
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
# print(df[['purchase_frequency_days','frequency_of_purchases']].head(10))

#finiding idential row

print((df['discount_applied'] == df['promo_code_used']).all())
# print(df)

df = df.drop('promo_code_used',axis=1)
print(df)


from sqlalchemy import create_engine

engine = create_engine('mssql+pyodbc://localhost\\SQLEXPRESS/customer_behaviour?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes')

df.to_sql('customer_data', engine, if_exists='replace', index=False)
print("Data exported to SQL Server successfully!")

