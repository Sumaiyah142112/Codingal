import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv('Iris Dataset.csv')

df.head(5)

df.isnull().sum()
df.describe()

labels= ['Id','SepalLengthCm','SepalWidthCm','PetalLengthCm','PetalWidthCm']
for label in labels:
    print('Distrbution of: ',label)
    sns.boxplot(x= df[label])
    plt.show()

sns.heatmap(df.corr(numeric_only=True),annot=True,cmap='coolwarm')
plt.title('Correlation Between Feature')
plt.show()

labels= ['Id','SepalLengthCm','SepalWidthCm','PetalLengthCm','PetalWidthCm']
for label in labels:
    print('Distribution of: ',label)
    sns.histplot(df[label],kde=True)
    plt.show()

labels= ['Id','SepalLengthCm','SepalWidthCm','PetalLengthCm','PetalWidthCm']
for label in labels:
    print('Skewness of: ',label,':',df[label].skew())


df['Species'].value_counts()

features = ['SepalLengthCm', 'SepalWidthCm','PetalLengthCm', 'PetalWidthCm']
for feature in features:
    plt.figure(figsize=(6,4))
    sns.boxplot(x='Species',y=feature,data=df)
    plt.title(f'{feature} vs Species')
    plt.show()

sns.pairplot(df,hue='Species')
plt.show()

mean_SP = df.groupby('Species').mean()
print(mean_SP)