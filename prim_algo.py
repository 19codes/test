import heapq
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
def prim_mst(graph, start='a'):
    mst_set = set()
    min_heap = []
    mst_edges = []
    total_weight = 0
    mst_set.add(start)
    for v, w in graph[start]:
        heapq.heappush(min_heap, (w, start, v))
    while min_heap and len(mst_set) < len(graph):
        weight, u, v = heapq.heappop(min_heap)
        if v not in mst_set:
            mst_set.add(v)
            mst_edges.append((u, v, weight))
            total_weight += weight
            for to, w in graph[v]:
                if to not in mst_set:
                    heapq.heappush(min_heap, (w, v, to))
    return total_weight, mst_edges
total_weight, mst = prim_mst(graph, start='a')
print("Total weight of MST:", total_weight)
print("Edges in MST:")
for u, v, w in mst:
    print(f"{u} - {v} (weight {w})")