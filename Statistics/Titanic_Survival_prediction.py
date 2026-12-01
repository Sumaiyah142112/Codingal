import pandas as pd
import numpy as np
import statistics as stats
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv("Titanic Dataset.csv")

print(df.head(5))
df.isnull().sum()

num_data = df.drop(['Name','Ticket','Cabin','Gender','Embarked'],axis=1)

labels = ['PassengerId','Survived','Pclass','Age','SibSp','Parch','Fare']

for label in labels:
    plt.boxplot(num_data[label])
    print("Distribution of ",label)
    plt.show()

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
num_data = scaler.fit_transform(num_data)
print(num_data)
