numbers = [4, 9, 0, 7]
limit = 6

# TODO: print the numbers up to the first 0 (break), then the odd numbers below limit (continue)
for i in range(len(numbers)): 
        if numbers[i] == 0:
            break
        print(numbers[i])

for j in range(limit):
     if j % 2 == 0:
        continue
     print(j)
