import pandas as pd
import numpy as np
import statistics as stats
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv("Titanic Dataset.csv")

print(df.head(5))
df.isnull().sum()

sns.set_style('whitegrid')

sns.countplot(data= df,x='Survived')
plt.show()

sns.countplot(data=df,x='Gender',hue='Survived')
plt.show()

#Customize count plots
sns.countplot(data= df,x='Survived',palette='winter')
plt.show()

sns.countplot(data=df,x='Gender',hue='Survived',palette='winter')
plt.show()

sns.countplot(x='Embarked',data=df)
plt.show()


#Customized Embarked countplot

sns.countplot(x='Embarked',data=df)
plt.xticks(rotation=30,fontsize=10)
plt.show()
