import pandas as pd

# Createing Data-structure Series 

x = [1,2,3,4,5,6]
y = pd.Series(x,index=['a','b','c','d','e','f'],dtype="float",name="Pandas")
print(y)
print(x[2])


dic = {"name": ["jenil","Gajjar","Vraj","Patel"],
       "Age" : [22,23,24,25],
       "id ": [1,2,3,4]}
a = pd.Series(dic)
print(a)



z = pd.Series(12,index=[1,2,3,4,5,6])
print(z)


a = pd.Series(12,index=[1,2,3,4,5,6])
c = pd.Series(12,index=[1,2,3,4])
print(a+c)
