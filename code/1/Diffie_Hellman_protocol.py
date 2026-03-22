import random

p = 13
q = 23

b = random.randint(1, 1024)

d_b = q ** b % p
print(f"d_b: {d_b}")

d_a = int(input('d_a: '))

k_b = d_a ** b % p
print(f"k_b: {k_b}")

k_a = int(input("k_a: "))

print(k_a == k_b)
