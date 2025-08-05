# import pandas as pd
# print(pd.__version__)
import pandas as pd

df = pd.read_csv('pandasEx.csv')
print(df)

print(df.describe())
print(df.info())
print(df['Name'].value_counts())
