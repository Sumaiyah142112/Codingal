import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv('Bestsellers.csv')

df.head(5)
df.isnull().sum()


for col in ['Name','Author','Genre']:   
    print(df[col].value_counts(normalize=True).head(10)*100,'\n')


bins= [0,3,5]
Rating_labels = ['Good','Excellent']
df['binned_Rating'] = pd.cut(df['User Rating'],bins,labels=Rating_labels)

labels = ['User Rating','Reviews','Price','Year']

for label in labels:
    sns.distplot(df[label])
    print('Distribution of: ',label)
    plt.show()
    print('Skewness: ',df[label].skew())

#Assosciation Between User Rating and Genre
sns.boxplot(data=df,x= 'User Rating',y='Genre')
plt.show()

plt.scatter(data=df,x='User Rating',y='Price')
plt.title('Association Between Quantative Variables')
plt.show()
