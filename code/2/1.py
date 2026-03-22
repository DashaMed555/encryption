from bitarray import bitarray
from bitarray.util import ba2int, int2ba
import numpy as np

s_box = np.array([
    [1, 13, 4, 6, 7, 5, 14, 4],
    [15, 11, 11, 12, 13, 8, 11, 10],
    [13, 4, 10, 7, 10, 1, 4, 9],
    [0, 1, 0, 1, 1, 13, 12, 2],
    [5, 3, 7, 5, 0, 10, 6, 13],
    [7, 15, 2, 15, 8, 3, 13, 8],
    [10, 5, 1, 13, 9, 4, 15, 0],
    [4, 9, 13, 8, 15, 2, 10, 14],
    [9, 0, 3, 4, 14, 14, 2, 6],
    [2, 10, 6, 10, 4, 15, 3, 11],
    [3, 14, 8, 9, 6, 12, 8, 1],
    [14, 7, 5, 14, 12, 7, 1, 12],
    [6, 6, 9, 0, 11, 6, 0, 7],
    [11, 8, 12, 3, 2, 0, 7, 15],
    [8, 2, 15, 11, 5, 9, 5, 5],
    [12, 12, 14, 2, 3, 11, 9, 3]
])

def str_to_ba(string):
    ba = bitarray()
    for c in string:
        ba += int2ba(ord(c), 8)
    return ba

def ba_to_str(ba):
    ba_8_bits = [ba[k*8:(k+1)*8] for k in range(len(ba) // 8)]
    string = ''
    for bits_8 in ba_8_bits:
        string += chr(ba2int(bits_8))
    return string

def f(r_ba, k_ba):
    r_i = ba2int(r_ba)
    k_i = ba2int(k_ba)
    sum_r_k = int2ba((r_i + k_i) % (2 ** 32), 32)
    print('(r_ba + k_ba) % (2^32): ', sum_r_k, '\n')

    sum_r_k_4_bits = [sum_r_k[k * 4:(k + 1) * 4] for k in range(8)]
    print('sum_r_k_4_bits: ', sum_r_k_4_bits)
    sum_r_k_4_bits_s_box = [int2ba(s_box[ba2int(bits_4)][i].item(), 4) for i, bits_4 in enumerate(sum_r_k_4_bits)]
    print('sum_r_k_4_bits_s_box: ', sum_r_k_4_bits_s_box)
    sum_r_k_s_box = bitarray()
    for bits_4 in sum_r_k_4_bits_s_box:
        sum_r_k_s_box += bits_4
    print('sum_r_k_s_box: ', sum_r_k_s_box, '\n')

    shift = 11
    sum_r_k_s_box_shifted = sum_r_k_s_box[shift:] + sum_r_k_s_box[:shift]
    print('sum_r_k_s_box_shifted_left: ', sum_r_k_s_box_shifted, '\n')
    return sum_r_k_s_box_shifted

def one_round(l_ba, r_ba, k_ba):
    sum_r_k_s_box_shifted = f(r_ba, k_ba)

    r_ba_ = r_ba
    r_ba = l_ba ^ sum_r_k_s_box_shifted
    l_ba = r_ba_
    print('r_ba: ', r_ba)
    print('l_ba: ', l_ba)

    return l_ba, r_ba


def main():
    name = 'Medvedeva'
    key = 'Thursday'

    name_ba = str_to_ba(name)
    name_ba_chunks = [name_ba[k * 8:(k + 1) * 8] for k in range(len(name))]
    print('name_ba_chunks: ', name_ba_chunks)

    key_ba = str_to_ba(key)
    key_ba_chunks = [key_ba[k * 8:(k + 1) * 8] for k in range(len(key))]
    print('key_ba_chunks: ', key_ba_chunks, '\n')

    l_ba = name_ba[:32]
    r_ba = name_ba[32:64]
    k_ba_1 = key_ba[:32]
    k_ba_2 = key_ba[32:]
    print('l_ba:', l_ba)
    print('r_ba:', r_ba)
    print('k_ba:', k_ba_1, '\n')

    l_ba, r_ba = one_round(l_ba, r_ba, k_ba_1)
    l_ba, r_ba = one_round(l_ba, r_ba, k_ba_2)

    result = ba_to_str(r_ba) + ba_to_str(l_ba)
    print('RESULT: ', result)

    l_ba, r_ba = one_round(r_ba, l_ba, k_ba_2)
    l_ba, r_ba = one_round(l_ba, r_ba, k_ba_1)

    result = ba_to_str(r_ba) + ba_to_str(l_ba)
    print('RESULT: ', result)


if __name__ == '__main__':
    main()
