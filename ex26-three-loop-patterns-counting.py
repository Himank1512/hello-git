marks = [72, 45, 100, 58, 91]

passed = 0
total = 0
found_100 = False

for mark in marks:
    if mark >= 60:
        passed += 1
    total += mark

average = total / len(marks)

for mark in marks:
    if mark == 100:
        found_100 = True
        break

print(f"Passed: {passed}")
print(f"Average: {average:.1f}")
print(f"Found 100: {found_100}")
