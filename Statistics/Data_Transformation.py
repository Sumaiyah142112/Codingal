import pandas as pd
import numpy as np
import statistics as stats
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv("Titanic Dataset.csv")


df.head(5)

df.dtypes

nomianl_cat = ['Name','Ticket','Cabin']

ordinal_cat = ['Embarked','Gender']


df['Gender'].value_counts()

gender_categories= ['Female','Male']

df['Gender'] = pd.Categorical(df['Gender'],gender_categories,ordered=True)

median_index= np.median(df['Gender'].cat.codes)
median_gender=gender_categories[int(median_index)]
print(median_gender)


df['Embarked'].value_counts()

embarked_categories= ['S','C','Q']

df['Embarked'] = pd.Categorical(df['Embarked'],embarked_categories,ordered=True)

median_index= np.median(df['Embarked'].cat.codes)
median_embarked=embarked_categories[int(median_index)]
print(median_embarked)