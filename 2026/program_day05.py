# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 23:35:08 2026

@author: andre
"""

def apply(button: str, time: int) -> int:
    op = button[1:-1]
    if op == 'oct':
        new_time = int(oct(time)[2:])
    elif op == 'bksp':
        digits = len(str(time))
        new_time = int(str(time)[:-1]) if digits != 1 else 0
    elif '->' in op:
        old, new = op.split('->')
        new_time = int(str(time).replace(old, new))
    elif op.startswith('/'):
        new_time = time // int(op[1:])
    elif op.startswith('*'):
        new_time = time * int(op[1:])
    else:
        new_time = int(str(time) + op)
    return new_time

def press_buttons(time: int, presses: int, buttons: list[str]) -> set[int]:
    if presses <= 0:
        return {time}
    numbers = set()
    for button in buttons:
        new_time = apply(button, time)
        numbers |= press_buttons(new_time, presses-1, buttons)
    return numbers

def sum1(input_file: str) -> int:
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        buttons = f.read().split() 
    start_time = 0
    presses = 3
    numbers = press_buttons(start_time, presses, buttons)
    return sum(numbers)

def sum2(input_file: str) -> int:
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        buttons = f.read().split()
    numbers = set()
    start_time = 0
    stack = []
    stack.append(start_time)
    while stack:
        time = stack.pop()
        numbers.add(time)
        for button in buttons:
            new_time = apply(button, time)
            if len(str(new_time)) <= 4 and new_time not in numbers:
                stack.append(new_time)
    return sum(numbers)


if __name__ == '__main__':
    print(sum1('input_day5.txt'))
    print(sum2('input_day5.txt'))
