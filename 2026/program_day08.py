# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 22:14:32 2026

@author: andre
"""

import math

def password1(input_file: str) -> str:
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        lines = f.readlines()
    seed = lines[0].strip().split(': ')[1]
    start = int(lines[1].strip().split(': ')[1]) - 1
    length = int(lines[2].strip().split(': ')[1])
    end = start + length
    string = seed
    step = 1
    while len(string) < end:
        letters = string[step-1:2*step-1]
        string += letters[::-1]
        step += 1     
    return string[start:end]

def password2(input_file: str) -> str:
    amount = 100000000000000
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        lines = f.readlines()
    seed = lines[0].strip().split(': ')[1]
    start = int(lines[1].strip().split(': ')[1]) - 1 + amount
    length = int(lines[2].strip().split(': ')[1])
    end = start + length
    step_req = math.ceil((-1 + math.sqrt(1 + 8*(end - len(seed)))) / 2)
    len_string = ((step_req+1)*step_req) // 2 + len(seed)
    offset = len_string - end
    new_start = step_req + offset - 1
    new_end = new_start + length
    string = seed
    step = 1
    while len(string) < new_end:
        letters = string[step-1:2*step-1]
        string += letters[::-1]
        step += 1   
    return string[new_end-1:new_start-1:-1]


if __name__ == '__main__':
    print(password1('input_day8.txt'))
    print(password2('input_day8.txt'))
