#import libreries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

dataframe = pd.read_csv(r"C:\Users\parth\Downloads\Zomato-data-.csv") # r is used for Raw String.
print(dataframe.head())

#convert rate in flot  , data cleaning
def convertrate(value):
    value = str(value).split('/')
    value = value[0]
    return float(value)

dataframe['rate'] = dataframe['rate'].apply(convertrate) 
print(dataframe.head())

dataframe.info()
print(dataframe.isnull().sum())

sns.countplot(data = dataframe , x="type")
plt.xlabel("diffrent type of restorent")
plt.show()

group_data = dataframe.groupby("type")['votes'].sum()
#group = dataframe.groupby("type")
#group_data = group["votes"].sum()
print(group_data)
print(type(group_data))

#convert series into dataframe
result = pd.DataFrame({'vote' :group_data})
print(type(result))

plt.plot(result ,c = "red" ,marker='*' )
plt.xlabel('type of labels')
plt.ylabel('votes')
plt.show()

#Identify the Most Voted Restaurant
max_vote = dataframe['votes'].max()
retorent_with_maximum_vote =dataframe.loc[dataframe['votes'] == max_vote , 'name']
print("restorent with maximum votes is :")
print(retorent_with_maximum_vote)

sns.countplot(dataframe['online_order'])
plt.xlabel('online order')
plt.ylabel('count')
plt.show()

plt.hist(dataframe['rate'] , bins=5)
plt.title("rate distribution")
plt.show()

'''coupel_data = dataframe['approx_cost(for two people)']
sns.countplot(x=coupel_data)
plt.xlabel('coupel rate')
plt.ylabel('count')
plt.show'''

sns.countplot(
    data=dataframe,
    x="approx_cost(for two people)"
)

plt.xlabel("Approx Cost for Two People")
plt.ylabel("Count")
plt.show()

'''plt.figure(figsize=(6,6))
sns.boxplot(data=dataframe,x='online_order' , y='rate')
plt.show'''

plt.figure(figsize=(6,6))
sns.boxplot(data=dataframe, x='online_order', y='rate')
plt.show()