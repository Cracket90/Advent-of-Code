# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 10:18:48 2026

@author: andre
"""

def most_common(input_file: str) -> int:
    counter: dict[int,int] = {}
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        ids = [int(line.strip()) for line in f]
    for id in ids:
        counter[id] = counter.get(id, 0) + 1
    ordered_ids = sorted(counter, key= lambda id: counter[id])
    return ordered_ids[-1] * ordered_ids[-2] * ordered_ids[-3]

def least_common(input_file: str) -> int:
    counter: dict[int,int] = {}
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        ids = [int(line.strip()) for line in f]
    for id in ids:
        counter[id] = counter.get(id, 0) + 1
    ordered_ids = sorted(counter, key= lambda id: counter[id])
    return ordered_ids[0] * ordered_ids[1] * ordered_ids[2]


if __name__ == '__main__':
    print(most_common('input_day1.txt'))
    print(least_common('input_day1.txt'))
