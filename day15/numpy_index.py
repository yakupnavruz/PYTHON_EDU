import numpy as np



numbers = np.array([0,5,10,15,20,25,50,75])

result = numbers[5]
result1 = numbers[-1]
result2 = numbers[0:3]
result3 = numbers[:3]
result4 = numbers[:]
result5 = numbers [::-1]

print(result)
print(result1)
print(result2)
print(result3)
print(result4)
print(result5)

print(f"--------------------------------------------\n")

numbers2 = np.array([[0,5,10],[15,20,25],[50,74,85]])

result6 = numbers2[0]
result7 = numbers2[2]
result8 = numbers2[2,0]
result9 = numbers2[:,2]
result10 = numbers2[:2,:2]

print(result6)
print(result7)
print(result8)
print(result9)
print(result10)

print(f"--------------------------------------------\n")


arr1 = np.arange(0,10)
#arr2 = arr1 # referans kopyalaması (adresler aynı değişiklik her isinde de olur)
arr2 = arr1.copy() # farklı adres oluşturulur kopyalanır(adresler farklı olur ve değişiklik her ikisinde ayrı ayrı kalır)
arr2[0] = 20

print(arr1)