# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 11:50:23 2026

@author: andre
"""

from typing import Any
from z3 import Real, Solver, sat

def calculate(location: str, instructions: dict[str,set[tuple[Any,...]]], known: dict[str,tuple[int,int]]) -> None:
    for instruction in instructions[location]:
        op, *values = instruction
        match op:
            case 'from':
                target, d = values
                if target in known:
                    tx, ty = known[target]
                    known[location] = tx + d[0], ty + d[1]
                    return
            case 'between':
                target1, target2 = values
                if target1 in known and target2 in known:
                    t1x, t1y = known[target1]
                    t2x, t2y = known[target2]
                    known[location] = (t1x + t2x) // 2, (t1y + t2y) // 2
                    return

def coordinates1(input_file: str) -> tuple[int,int]:
    shovel = 'SHOVEL'
    known: dict[str,tuple[int,int]] = {}
    instructions: dict[str,set[tuple[Any,...]]] = {}
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        for line in f:
            instruction = line.strip().split()
            location = instruction[0]
            if 'at' in instruction:
                known[location] = tuple(map(int, instruction[-1].split(',')))   # type: ignore
            elif 'from' in instruction:
                target = instruction[-1]
                dx, dy = map(int, instruction[2].split(','))
                instructions[location] = instructions.get(location, set()) | {('from', target, (dx, dy))}
            elif 'between' in instruction:
                target1 = instruction[3]
                target2 = instruction[-1]
                instructions[location] = instructions.get(location, set()) | {('between', target1, target2)}
    while shovel not in known:
        for location in set(instructions) - set(known):
            calculate(location, instructions, known)
    return known[shovel]

def coordinates2(input_file: str) -> tuple[int,int]:
    barrel = 'X'
    solver = Solver()
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        for line in f:
            instruction = line.strip().split()
            location = instruction[0]
            lx, ly = Real(location + '_x'), Real(location + '_y')
            if 'at' in instruction:
                x, y = map(int, instruction[-1].split(','))
                solver.add(lx == x, ly == y)
            elif 'from' in instruction:
                target = instruction[-1]
                tx, ty = Real(target + '_x'), Real(target + '_y')
                dx, dy = map(int, instruction[2].split(','))
                solver.add(lx == tx + dx, ly == ty + dy)
            elif 'between' in instruction:
                target1 = instruction[3]
                target2 = instruction[-1]
                t1x, t1y = Real(target1 + '_x'), Real(target1 + '_y')
                t2x, t2y = Real(target2 + '_x'), Real(target2 + '_y')
                solver.add(2 * lx == t1x + t2x, 2 * ly == t1y + t2y)
    bx, by = Real(barrel + '_x'), Real(barrel + '_y')
    if solver.check() != sat:
        raise ValueError("Nessuna soluzione trovata")
    model = solver.model()
    return int(model[bx].as_fraction()), int(model[by].as_fraction())   # type: ignore


if __name__ == '__main__':
    print(coordinates1('input_day7.txt'))
    print(coordinates2('input_day7.txt'))
