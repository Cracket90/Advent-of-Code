# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 09:03:08 2026

@author: andre
"""

def is_repeated(sequence: str, barcode: str) -> bool:
    seq_len = len(sequence)
    if seq_len == len(barcode):
        return True
    q_mark = '?'
    for index, char in enumerate(barcode[seq_len:]):
        seq_index = index % seq_len
        if char == q_mark:
            continue
        elif sequence[seq_index] == q_mark:
            sequence = sequence[:seq_index] + char + sequence[seq_index+1:]
        else:
            if char != sequence[seq_index]:
                return False
    return True

def instructions1(input_file: str) -> int:
    tot = 0
    q_mark = '?'
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        barcodes = [line.strip() for line in f]
    for barcode in barcodes:
        colors = set(barcode) - set(q_mark)
        if len(colors) < 2:
            tot += 1
        else:
            min_length = len(colors)
            while True:
                sequence = barcode[:min_length]
                if is_repeated(sequence, barcode):
                    tot += min_length
                    break
                min_length += 1
    return tot

def instructions2(input_file: str) -> int:
    q_mark = '?'
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        lines = [line.strip() for line in f]
    barcode = ''.join(lines)
    colors = set(barcode) - set(q_mark)
    if len(colors) < 2:
        return 1
    min_length = len(colors)
    while True:
        sequence = barcode[:min_length]
        if is_repeated(sequence, barcode):
            break
        min_length += 1
    return min_length


if __name__ == '__main__':
    print(instructions1('input_day4.txt'))
    print(instructions2('input_day4.txt'))
