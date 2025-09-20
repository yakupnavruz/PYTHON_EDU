import pandas as pd

s1 = pd.Series([3,2,0,1])
s2 = pd.Series([0,3,7,2])

data = dict(apples = s1, oranges = s2)
df = pd.DataFrame(data)

print(df)

print("---------------------------------------------------\n")

df1 = pd.DataFrame()
print(df1)

print("---------------------------------------------------\n")

data1_list =[["ahmet", 50], ["mehmet", 60], ["ali", 70], ["ömer", 80]]
data2_dict = {
    "name": ["ahmet", "ali", "yağmur", "çınar"],
    "grade": [50,60,70,80]
}

data3_dictlist = [
    {"Name": "çınar", "Grade":100},
    {"Name": "özge", "Grade":30},
    {"Name": "aslan", "Grade":50},
    {"Name": "nar", "Grade":60}
]

df2 = pd.DataFrame(data1_list, columns= ["NAME", "GRADE"], index= [1,2,3,4])
df3 = pd.DataFrame(data2_dict, index= [1,2,3,4])
df4 = pd.DataFrame(data3_dictlist, index=[1,2,3,4])

print(df2, "\n")

print(df3, "\n")

print(df4)
print("---------------------------------------------------\n")
