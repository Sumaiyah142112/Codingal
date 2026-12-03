import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv('Titanic Dataset.csv')

df.head(5)
df.isnull().sum()

min_age = df['Age'].min()
print("Minimum Age: ",min_age)

max_age = df['Age'].max()
print('Maximum Age: ',max_age)

bins = [0,15,30,45,60,75]

df['Binned_age'] = pd.cut(df['Age'],bins)

print(df[['Binned_age','Age']].head())

age_labels = ['Young','Young-Adult','Middle Aged','Middle-Older Age','Senior']

df['Binned_age']= pd.cut(df['Age'],bins,labels= age_labels)


df['Binned_age'].value_counts().plot(kind='bar')
plt.title('Dance Class Age distribution')
plt.xlabel('Ages')
plt.ylabel('Count')
plt.show()

labels = ['PassengerId','Age','Survived','Pclass','SibSp','Parch','Fare']
for label in labels:
    print('Distribution Of: ',label)
    sns.displot(df[label])
    plt.show()
    print('Skewness: ',df[label].skew())

df['log_SibSp'] = np.log(df['SibSp'])
df['log_Parch'] = np.log(df['Parch'])
df['log_Fare'] = np.log(df['Fare'])

