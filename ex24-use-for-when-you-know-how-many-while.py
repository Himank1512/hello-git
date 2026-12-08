laps = 3
word = "IIM"
goal = 100
step = 30
savings = 0
# TODO: a for loop over range(laps), a for loop over word, a while loop until savings reach goal
for i in range(len(word)):
    if len(word) == 1:
        break
    print('Lap', i)
for ch in word:
    print(ch)
while savings<goal:
    savings+=step
print(savings)
