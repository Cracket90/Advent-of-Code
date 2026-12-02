# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 13:14:14 2026

@author: andre
"""

def total_distance(program: str) -> int:
    tot = 0
    colors = 'roygbv'
    pos = {color: index for index, color in enumerate(colors)}
    current = 'r'
    for next in program:
        distance = pos[next] - pos[current]
        if distance <= 0:
            distance += 6
        tot += distance
        current = next 
    return tot

def distance1(input_file: str) -> int:
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        program = f.read().strip()
    return total_distance(program)

def distance2(input_file: str) -> int:
    colors = 'roygbv'
    counter = dict.fromkeys(colors, 0)
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        program = f.read().strip()
    for color in program:
        counter[color] += 1
    rearranged_program = 'r' * counter['r']
    for i in range(len(colors)-1, 0, -1):
        rearranged_program += colors[i] * counter[colors[i]]
    return total_distance(rearranged_program)
   

if __name__ == '__main__':
    print(distance1('input_day2.txt'))
    print(distance2('input_day2.txt'))
