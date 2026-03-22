import random

p = 17
q = 19

n = p * q

f = (p - 1) * (q - 1)
# while True:
#     flag = False
#     d = random.randint(2, f - 1)
#     for i in range(2, f):
#         if f % i == 0 and d % i == 0:
#             flag = True
#             break
#     if not flag:
#         break

# while True:
#     e = random.randint(2, f - 1)
#     if (d * e) % f == 1:
#         break

d = 71
e = 215

print(f'Public key: ({e}, {n})')
print(f'Secret key: ({d}, {n})')

letter_codes = {letter: i for i, letter in enumerate(list('abcdefghijklmnopqrstuvwxyz ABCDEFGHIJKLMNOPQRSTUVWXYZАБВГДЕËЖЗИЙКЛМНОПРСТУФХЦШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцшщъыьэюя'))}
i_to_letter = {i: letter for letter, i in letter_codes.items()}

name = 'Медведева'
h_last = 32
h = None
for c in name:
    h = ((h_last + letter_codes[c]) ** 2) % n
    h_last = h

s = (h ** d) % n
print(f'H: {h}')
print(f'S: {s}')

e_ = 103
n_ = 209
h_ = 42
s_ = 158
m = (s_ ** e_) % n_
print(m == h_)
