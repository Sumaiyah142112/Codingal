import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv('Titanic Dataset.csv')

sns.countplot(x='Gender',hue='Survived',data = df)
plt.title('Survival count based on Gender')
plt.show()

sns.countplot(x='Pclass',hue='Survived',data = df)
plt.title('Survival count based on Passenger class')
plt.show()

sns.histplot(data = df['Age'],kde= False,bins= 40)
plt.title('Age distribution of Passengers')
plt.xlabel('Age')
plt.ylabel('Count')
plt.show()

sns.countplot(x= 'Gender',data = df)
plt.title('Count of passengers based on gender')
plt.show()

sns.countplot(data=df,x='Survived',hue='SibSp',palette='mako')
plt.title('Relation Between Sibsp And Survival')
plt.show()

sns.countplot(data=df,x='Survived',hue='Parch',palette='mako')
plt.title('Relation Between Parch And Survival')
plt.show()

sns.histplot(df['Fare'],kde= True)
plt.title('Fare Distribution')
plt.xlabel('Fare amount')
plt.ylabel('Frequency')
plt.show()

sns.boxplot(x='Pclass',y='Age',data=df,palette='winter')
plt.title('Age distribution per Passenger Class')
plt.show()

sns.heatmap(df.corr(numeric_only=True),annot=True,cmap='coolwarm')
plt.title('Correlation Table')
plt.show()
