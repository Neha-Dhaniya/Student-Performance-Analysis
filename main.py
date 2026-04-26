import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("C:\\Users\\Hp\\Desktop\\student performace analysis\\archive (2)\\Expanded_data.csv")
print(df.head())
df.describe() 
df.info()
df.isnull().sum()
df=df.drop("Unnamed: 0",axis=1)
print(df.head())
#df["WklyStudyHours"]=df["WklyStudyHours"].str.replace("5-Oct","5-10")
ax = sns.countplot(data=df, x="Gender")
ax.bar_label(ax.containers[0])
plt.title("Gender Distribution")
plt.show()

#parenteducation impact on student scores
gb= df.groupby("ParentEduc").agg({"MathScore":"mean","ReadingScore":"mean","WritingScore":"mean"})
print(gb)
#showing this data using heatmap
sns.heatmap(gb, annot= True)
plt.title("Relationship between parent education and student score")
plt.show() #from above chart we have conclude that the education of parent have good impact on student score

#parents marital status impact on student scores
gb1= df.groupby("ParentMaritalStatus").agg({"MathScore":"mean","ReadingScore":"mean","WritingScore":"mean"})
print(gb1)
#showing this data using heatmap
sns.heatmap(gb1, annot= True)
plt.show()  #from the aobe chart we conculde that parent marital status have no impact on student score

#checkinoutlier in Mathscores
sns.boxplot(data=df,x="MathScore")
plt.show()

print(df["EthnicGroup"].unique())
#distribution of ethnic group
groupA= df.loc[(df["EthnicGroup"]=="group A")].count()
groupB= df.loc[(df["EthnicGroup"]=="group B")].count()
groupC= df.loc[(df["EthnicGroup"]=="group c")].count()
groupD= df.loc[(df["EthnicGroup"]=="group D")].count()
groupE= df.loc[(df["EthnicGroup"]=="group E")].count()

l=["group A", "group B","group C", "group D", "group E"]
myList=[groupA["EthnicGroup"], groupB["EthnicGroup"] ,groupC["EthnicGroup"],groupD["EthnicGroup"],groupE["EthnicGroup"]]
print(myList)
plt.pie(myList,labels=l, autopct= "%1.2f%%")
plt.title("distribution of Ethnic group")
plt.show()

