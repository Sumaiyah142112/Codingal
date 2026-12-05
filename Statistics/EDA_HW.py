import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('StudentsPerformance.csv')

print(df.isnull().sum())
print(df.head(5))

print(df.describe())

labels = ['gender','race/ethnicity','parental level of education','test preparation course']
for label in labels:
    print('Countplot of: ',label)
    sns.countplot(x=df[label])
    plt.title(f'Countplot of {label}')
    plt.show()

df['race/ethnicity'].value_counts().plot.pie(autopct='%1.2f%%')
plt.title('Pie chart for Race')
plt.show()
df['parental level of education'].value_counts().plot.pie(autopct='%1.2f%%')
plt.title('Pie chart for Parental level of Education')
plt.show()

sns.countplot(x='gender',hue='race/ethnicity',data=df)
plt.title('No.of students based on race')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.show()

sns.countplot(x='gender',hue='lunch',data=df)
plt.title('No.of students based on lunch options')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.show()

ske = ['math score','reading score','writing score']
for label in ske:
    print('Distribution of: ',label)
    sns.histplot(data=df,x=df[label],bins= 40)
    plt.show()
    print('Skewness of: ',label,': ',df[label].skew())

sns.boxplot(x='gender',y='math score',data=df,palette='winter')
plt.title('Association between gender and math score')
plt.show()

plt.figure(figsize=(9,11))
sns.heatmap(df.corr(numeric_only=True),cmap ='coolwarm',annot= True)
plt.title('Correlation bw features')
plt.show()

