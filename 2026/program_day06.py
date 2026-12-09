# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 10:28:50 2026

@author: andre
"""

from collections import deque

def find_center(corners: list[int], graph: dict[int,set[int]]) -> int:
    seen = set(corners)
    queue = deque(corners)
    last_node = corners[0]
    while queue:
        last_node = queue.popleft()
        for adj in graph[last_node]:
            if adj not in seen:
                seen.add(adj)
                queue.append(adj)
    return last_node

def middle(input_file: str) -> int:
    graph: dict[int,set[int]] = {}
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        for line in f:
            part1, part2 = line.strip().split('-')
            node = int(part1)
            adjacent = set(map(int, part2.split(',')))
            graph[node] = graph.get(node, set()) | adjacent
            for adj in adjacent:
                graph[adj] = graph.get(adj, set()) | {node}
    corners = [node for node in graph if len(graph[node]) == 2]
    return find_center(corners, graph)

def find_path(start: int, end: int, graph: dict[int,set[int]]) -> list[int]:
    seen = {start}
    queue = deque([start])
    parent: dict[int,int] = {}
    while queue:
        node = queue.popleft()
        if node == end:
            break
        for adj in graph[node]:
            if adj not in seen:
                seen.add(adj)
                queue.append(adj)
                parent[adj] = node
    path: list[int] = []
    curr = end
    while curr != start:
        path.append(curr)
        curr = parent[curr]
    path.append(start)
    path.reverse()
    return path

def id_2026(input_file: str) -> tuple[int,int]:
    coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    graph: dict[int,set[int]] = {}
    with open(input_file, mode= 'rt', encoding= 'utf-8') as f:
        for line in f:
            part1, part2 = line.strip().split('-')
            node = int(part1)
            adjacent = set(map(int, part2.split(',')))
            graph[node] = graph.get(node, set()) | adjacent
            for adj in adjacent:
                graph[adj] = graph.get(adj, set()) | {node}
    corners = [node for node in graph if len(graph[node]) == 2]
    head = corners[0]
    paths = [find_path(head, corners[1], graph), find_path(head, corners[2], graph), find_path(head, corners[3], graph)]
    grid: list[list[int]] = []
    seen: set[int] = set()
    if len(paths[0]) < len(paths[1]):
        tail = corners[1]
        length = len(paths[0])
        grid.append(paths[0])
        seen.update(paths[0])
    else:
        tail = corners[2]
        length = len(paths[1])
        grid.append(paths[1])
        seen.update(paths[1])
    for _ in range(length-1):
        head = list(graph[head] - seen)[0]
        tail = list(graph[tail] - seen)[0]
        row = find_path(head, tail, graph)
        grid.append(row)
        seen.update(row)
    prev_coordinates: dict[int,tuple[int,int]] = {}
    for y in range(length):
        for x in range(length):
            id = grid[y][x]
            if id in (1, 2, 3, 2026):
                prev_coordinates[id] = (x, y)
    x1, y1 = coordinates[1]
    x2, y2 = coordinates[2]
    x3, y3 = coordinates[3]
    px1, py1 = prev_coordinates[1]
    px2, py2 = prev_coordinates[2]
    px3, py3 = prev_coordinates[3]
    px2026, py2026 = prev_coordinates[2026]
    dx2, dy2, dx3, dy3 = x2-x1, y2-y1, x3-x1, y3-y1
    pdx2, pdy2, pdx3, pdy3 = px2-px1, py2-py1, px3-px1, py3-py1
    det = pdx2*pdy3 - pdx3*pdy2
    a = (dx2*pdy3 - dx3*pdy2) / det
    b = (pdx2*dx3 - pdx3*dx2) / det
    c = (dy2*pdy3 - dy3*pdy2) / det
    d = (pdx2*dy3 - pdx3*dy2) / det
    tx = x1 - (a*px1 + b*py1)
    ty = y1 - (c*px1 + d*py1)
    x2026 = a*px2026 + b*py2026 + tx
    y2026 = c*px2026 + d*py2026 + ty
    return round(x2026), round(y2026)


if __name__ == '__main__':
    print(middle('input_day6.txt'))
    print(id_2026('input_day6.txt'))
