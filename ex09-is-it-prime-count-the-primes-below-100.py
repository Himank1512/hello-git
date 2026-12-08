# Is it prime? Then count the primes below 100.

n = int(input("Number: "))

# Part 1: Check if n is prime
if n < 2:
    is_prime = False
else:
    is_prime = True
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            is_prime = False
            break

if is_prime:
    print(f"{n} is prime")
else:
    print(f"{n} is not prime")

# Part 2: Count primes below 100
prime_count = 0
for num in range(2, 100):
    num_is_prime = True
    for d in range(2, int(num ** 0.5) + 1):
        if num % d == 0:
            num_is_prime = False
            break
    if num_is_prime:
        prime_count += 1

print(f"Primes below 100: {prime_count}")
