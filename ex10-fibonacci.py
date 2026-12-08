# Fibonacci: each term is the sum of the two before it

# 1. The first 12 terms (a for loop: we know how many)
# TODO

# 2. The first term above one million (a while loop: we don't)
# TODO  

a = 0
b = 1
for i in range(12):
    print(a, end=' ')
    a,b = b, a+b
steps = 1
a,b = 0,1
print()
while b < 1_000_000:
    a,b = b,a+b
    steps+=1
print(f'Term {steps:,} is {b:,}, the first above a million')
print(f'Ratio of the last two terms: {b/a:.6f}')
