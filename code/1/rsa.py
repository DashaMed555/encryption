# import random
#
# p = 17
# q = 19
#
# n = p * q
#
# f = (p - 1) * (q - 1)
# # while True:
# #     flag = False
# #     d = random.randint(2, f - 1)
# #     for i in range(2, f):
# #         if f % i == 0 and d % i == 0:
# #             flag = True
# #             break
# #     if not flag:
# #         break
#
# # while True:
# #     e = random.randint(2, f - 1)
# #     if (d * e) % f == 1:
# #         break
#
# d = 71
# e = 215
#
# print(f'Public key: ({e}, {n})')
# print(f'Secret key: ({d}, {n})')
#
# letter_codes = {letter: i for i, letter in enumerate(list('abcdefghijklmnopqrstuvwxyz ABCDEFGHIJKLMNOPQRSTUVWXYZАБВГДЕËЖЗИЙКЛМНОПРСТУФХЦШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцшщъыьэюя'))}
# i_to_letter = {i: letter for letter, i in letter_codes.items()}
# message = 'neuro agents'
# message_in_numbers = [letter_codes[letter] for letter in message]
#
# # e_ = int(input(f'e: '))
# # n_ = int(input(f'n: '))
# e_ = 103
# n_ = 209
# message_encoded = [(number ** e_) % n_ for number in message_in_numbers]
# print('message_encoded: ', message_encoded)
#
# encoded = [204, 81, 292, 292, 91, 87, 140, 0, 18, 182, 0]
# message_decoded_in_numbers = [(number ** d) % n for number in encoded]
# message_in_letters = ''.join([i_to_letter[i] for i in message_decoded_in_numbers])
# print(message_in_letters)
#
# # e 160
# # n 252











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

word = 'neuro'
word_in_numbers = [ord(letter) for letter in word]
word_in_letters = [chr(letter) for letter in word_in_numbers]
print(word_in_numbers)
print(word_in_letters)

# e_ = int(input(f'e: '))
# n_ = int(input(f'n: '))
# e_ = 103
# n_ = 209
message_encoded = [(number ** e) % n for number in word_in_numbers]
print('message_encoded: ', message_encoded)

message_decoded_in_numbers = [(number ** d) % n for number in message_encoded]
message_in_letters = ''.join([chr(i) for i in message_decoded_in_numbers])
print(message_in_letters)

# e 160
# n 252
