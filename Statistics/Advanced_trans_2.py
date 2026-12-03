import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv('Titanic Dataset.csv')

df.head(5)
df.isnull().sum()

sns.boxplot(data = df,x='Embarked',y='Age')
plt.title('Association between Embarked & Age')
plt.show()

plt.scatter(x= df['Survived'],y= df['Fare'])
plt.title('Association between Fare & Survived')
plt.ylabel('Fare')
plt.xlabel('Survived')
plt.show()

plt.scatter(x=df['Survived'],y = df['Parch'])
plt.ylabel('Survived')
plt.title('Association between Parch & Survived')
plt.xlabel('Parch')
plt.show()

plt.scatter(x=df['Survived'],y = df['SibSp'])
plt.ylabel('SibSp')
plt.title('Association between SibSp & Survived')
plt.xlabel('Survived')
plt.show()

association_categorical = pd.crosstab(df['Gender'],df['Embarked'])
print('Association between Categorical cloumns: \n',association_categorical)
