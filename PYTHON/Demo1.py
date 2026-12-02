
import pandas as pd
data=pd.read_csv('MTA_Daily_Ridership.csv')
print(data.shape)
print(data.info())
print(data.describe().T)
print(data.head())
print(data.isnull().sum()) #0
print(data.duplicated().sum()) #0

#find outliers
numeric_cols=data.select_dtypes(include='number').columns
for col in numeric_cols:
    Q1=data[col].quantile(.25)
    Q3=data[col].quantile(.75)
    IQR=Q3-Q1
    lower= Q1-1.5*IQR
    upper= Q3+1.5*IQR
    outliers=data[(data[col]<lower) | (data[col]>upper)]

    print(col,":",len(outliers),"outliers")
    print(outliers[["Date",col]].sort_values(by=col))
