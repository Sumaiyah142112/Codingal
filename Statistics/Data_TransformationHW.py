import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import StandardScaler

df = pd.read_csv('Bestsellers.csv')

print(df.head(5))
print(df.isnull().sum())

df['Genre'].value_counts
categories =['Non Fiction','Fiction']
df['num'] = pd.Categorical(df['Genre'],categories,ordered=True)
num_mean = np.mean(df['num'].cat.codes)
num_text = categories[int(num_mean)]

print('Median Value of feature Genre: ',num_text)

sns.countplot(df['Genre'])
plt.title("Bar chart of Genre")
plt.show()

df.groupby('Genre').size().plot(kind= 'pie',autopct = '%.2f')
plt.title("Pie chart of Genre")
plt.show()

numerical_only = df.drop(['Name','Author','Genre'],axis=1)
labels = ['Price','Reviews','User Rating','Year']

for label in labels:
    plt.boxplot(numerical_only[label])
    print("Boxplot of: ",label)
    plt.show()

st = StandardScaler()
numerical_columns = df.select_dtypes(include = ['number']).columns
num = st.fit_transform(df[numerical_columns])
print(num)