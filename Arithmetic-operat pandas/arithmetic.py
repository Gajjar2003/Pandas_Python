import pandas as pd

var = pd.DataFrame({"A":[1,2,3,4,5],"B":[6,7,8,9,10]})
var["c"] = var["A"] + var["B"]
print(var)


var = pd.DataFrame({"A":[1,2,3,4,5],"B":[6,7,8,9,10]})
var["c"] = var["A"] - var["B"]
print(var)


var = pd.DataFrame({"A":[1,2,3,4,5],"B":[6,7,8,9,10]})
var["c"] = var["A"] * var["B"]
print(var)


var = pd.DataFrame({"A":[1,2,3,4,5],"B":[6,7,8,9,10]})
var["c"] = var["A"] / var["B"]
print(var)


var = pd.DataFrame({"A":[1,2,3,4,5],"B":[6,7,8,9,10]})
var["c"] = var["A"] ** var["B"]
print(var)


var1 = pd.DataFrame({"A":[10,20,30,40,50],"B":[6,70,80,9,10]})
var1["Python"] = var1["A"] <= 20
var1["Html"] = var1["B"] >= 16
print(var1)