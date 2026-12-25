import pandas as pd

dic = {
    "A": [1, 2, 3, 4, 5],
    "B": [6, 7, 8, 9, 10],
    "C": [11, 12, 13, 14, 15],
    "D": [16, 17, 18, 19, 20]
}

var = pd.DataFrame(dic)

print(var)

var.to_csv("Python.csv", index=False)

print("CSV file created successfully!")


dic1 = {
    "A": [11, 21, 31, 41, 51],
    "B": [61, 71, 81, 91, 101],
    "C": [111, 121, 131, 141, 151],
    "D": [161, 171, 181, 191, 201]
}

var1 = pd.DataFrame(dic1)

print(var1)

var1.to_excel("HTML.xlsx", index=False)

print("Excel file created successfully!")


dic3 = {
  "jenil" : [1,2,3,4],
  "age" : [5,6,7,8]
}

var2 = pd.DataFrame(dic3)
var2.to_csv("Css.csv",index=False)
print(var2)