import pandas as pd

a = [1,2,3,4,5,6]

var = pd.DataFrame(a)
print(var)


b = {"name":[1,2,3,4,5,6],"age": [1,2,3,4,5,6]}
var1 = pd.DataFrame(b,columns=["age"])
print(var1)
print(var1["age"][3])


e = [[1,2,3,4,5],[1,2,3,4,5]]

var3 = pd.DataFrame(e)
print(var3)


g = {"a": pd.Series([1,2,3,4,5]),"b": pd.Series([1,2,3,4,5])}
var4 = pd.DataFrame(g)
print(var4)