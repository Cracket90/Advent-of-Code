# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 11:17:41 2026

@author: andre
"""

def squares1(input_file: str) -> int:
    tot = 0
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        map = [line.strip() for line in f]
    height = len(map)
    width = len(map[0])
    tree = '#'
    for y in range(height-1):
        for x in range(width-1):
            if map[y][x] == tree:
                for k in range(1, min(height-y, width-x)):
                    if map[y][x+k] == map[y+k][x] == map[y+k][x+k] == tree:
                        tot += 1
    return tot

def squares2(input_file: str) -> int:
    tot = 0
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        map = [line.strip() for line in f]
    height = len(map)
    width = len(map[0])
    tree = '#'
    for y in range(height-1):
        for x in range(width-1):
            if map[y][x] == tree:
                for k in range(1, max(height-y, width-x)):
                    for r in range(k):
                        if (y+r < height and y+k-r < height and y+k < height 
                            and x+k-r < width and x-r >= 0 and 0 <= x+k-2*r < width
                            and map[y+r][x+k-r] == map[y+k-r][x-r] == map[y+k][x+k-2*r] == tree):
                            tot += 1
    return tot
   

if __name__ == '__main__':
    print(squares1('input_day3.txt'))
    print(squares2('input_day3.txt'))
