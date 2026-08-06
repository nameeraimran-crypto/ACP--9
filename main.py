#input an integer value 
n = int(input("Enter the number: "))
p = int(input("Enter the power: "))
result = 1

#Iterates for p times: i=1 to p
for i in range(1, p+1): 
  result = result * n

print("\nResult =", result)