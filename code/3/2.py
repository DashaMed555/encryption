# # последовательность 3 ключей:
# # 44 41 54 4B 42 4A 41 43 4C 41 50 4C 56 58 4B 46 56 4C 41 50 41 54 4A 4C 44 4A
# # 26 байт
# # l1 + l2 + l3 = 26 байт
# # x = len(l1) * len(l2) * len(l3) длина кратна байту
# # мы знаем x
# # этих двух условий недостаточно для однозначного определения длин ключей
#
# # самый длинный ключ содержит следующую последовательность 0x41544A
# # этих условий достаточно для определения не только длин ключей, но и сами ключи
#
# from collections import defaultdict
#
# keys_bytes = '44 41 54 4B 42 4A 41 43 4C 41 50 4C 56 58 4B 46 56 4C 41 50 41 54 4A 4C 44 4A'.split(' ')
# sequence = '41544A'
# all_combinations = []
# all_combinations_suspected = []
# xs = []
# for i in range(1, 24):
#     key_1 = keys_bytes[:i]
#     key_1 = ''.join(key_1)
#     for j in range(i + 1, 26):
#         key_2 = keys_bytes[i:j]
#         key_2 = ''.join(key_2)
#         key_3 = keys_bytes[j:]
#         key_3 = ''.join(key_3)
#         len_key_1 = len(key_1) // 2
#         len_key_2 = len(key_2) // 2
#         len_key_3 = len(key_3) // 2
#         x = len_key_1 * len_key_2 * len_key_3
#         max_key = key_1 if len_key_1 > max(len_key_2, len_key_3) else key_2 if len_key_2 > max(len_key_1, len_key_3) else key_3
#         if sequence in max_key:
#             all_combinations.append([key_1, key_2, key_3])
#             xs.append(x)
#             if x == 1008:
#                 all_combinations_suspected.append([key_1, key_2, key_3])
# for combination, x in zip(all_combinations, xs):
#     print(combination, x)
#
# count = defaultdict(lambda: 0)
# for x in xs:
#     count[x] += 1
# print(sorted(count.items(), key=lambda i: i[1], reverse=True))
# for combination, x in zip(all_combinations_suspected, xs):
#     print(combination, x)
#
#
# # 4 4 18










# последовательность 3 ключей:
# 44 41 54 4B 42 4A 41 43 4C 41 50 4C 56 58 4B 46 56 4C 41 50 41 54 4A 4C 44 4A
# 26 байт
# l1 + l2 + l3 = 26 байт
# x = len(l1) * len(l2) * len(l3) длина кратна байту
# мы знаем x
# этих двух условий недостаточно для однозначного определения длин ключей

# самый длинный ключ содержит следующую последовательность 0x41544A
# этих условий достаточно для определения не только длин ключей, но и сами ключи

import math

m = []
keys = []
duplex = []
l_total = 26
i_max = math.ceil(l_total / 3)
i = 1

while i <= i_max:
    j = i
    j_max = math.floor((l_total - i) / 2)
    while j <= j_max:
        k = l_total - i - j
        p = [i * j * k, i, j, k]
        m.append(i * j * k)
        keys.append(p)
        j = j + 1
    i = i + 1
print(keys)
print(len(keys))
for m_ in m:
    if m.count(m_) > 1:
        duplex.append(m_)
for d in set(duplex):
    for key in keys:
        if key[0] == d:
            print(key)

