import math

pi1 = 0

for k in range(1000):
    pi1 += (-1) ** k / (2 * k + 1)

pi1 *= 4

print(f"Madhava, 1,000 terms:  {pi1:.10f}  error {abs(pi1 - math.pi):.1e}")

pi2 = 3
k = 1
count = 0

while abs(pi2 - math.pi) >= 1e-9:
    term = 4 / ((2 * k) * (2 * k + 1) * (2 * k + 2))

    if k % 2 == 1:
        pi2 += term
    else:
        pi2 -= term

    count += 1
    k += 1

print(f"Nilakantha, {count} terms: {pi2:.10f}  error {abs(pi2 - math.pi):.1e}")
