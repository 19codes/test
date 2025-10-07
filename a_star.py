graph = {
'a':[('b',6),('f',3)],
'b':[('a',6),('c',3),('d',2)],
'c':[('b',3),('d',1),('e',5)],
'd':[('b',2),('c',1),('e',8)],
'e':[('c',5),('d',8),('j',5),('i',5)],
'f':[('a',3),('g',1),('h',7)],
'g':[('f',1),('i',3)],
'h':[('f',7),('i',2)],
'i':[('g',3),('h',2),('e',5),('j',3)],
'j':[('e',5),('i',3)]
}

heuristics = {'a':10,'b':8,'c':5,'d':7,'e':3,'f':6,'g':5,'h':3,'i':1,'j':1}

import heapq

def astar_graph(graph, heuristics, start, goal):
    open_set = []
    heapq.heappush(open_set, (0 + heuristics[start], 0, start)) # (f, g, node)

    came_from = {}
    g_score = {start: 0}
    while open_set:
        f, g, current = heapq.heappop(open_set)

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor, weight in graph.get(current, []):
            tentative_g = g + weight
            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristics[neighbor]
                heapq.heappush(open_set, (f_score, tentative_g, neighbor))

    return None

def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path


start = 'a'
goal = 'j'

path = astar_graph(graph, heuristics, start, goal)

if path:
    print("A* Path from", start, "to", goal, ":", " -> ".join(path))
else:
    print("No path found.")