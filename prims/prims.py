import numpy as np

def read_matrix(inputfilename):
    f = open(inputfilename, 'r')
    n = int(f.readline().strip())
    rest = f.read().strip().split()
    adjMat = np.array([int(x) for x in rest]).reshape(n, n)
    return adjMat


def prim(m):
    n = len(m)  # the number of vertices is equal to the number of rows in the matrix
    distance = {}
    for i in range(1,n):
        distance[i] = m[0][i]

    nearest = {}
    for i in range(1,n):
        nearest[i] = 0

    for _ in range(n-1):
        cheapest_vertex, cheapest_weight = min(distance.items(), key=lambda pair: pair[1])
        distance.pop(cheapest_vertex)                           # remove an item from the dict. Removed values will default to None later.
        for dest, weight in enumerate(m[cheapest_vertex]):
            if ((distance.get(dest, None) is not None)          # if the destination has not been discarded from consideration
                    and weight < distance[dest]):               # and the weight of the found connection is less than the current best,
                distance[dest] = weight                         # update with a new best
                nearest[dest] = cheapest_vertex
    

    # Create the list of edges and calculate the total weight
    list_of_edges = list(map(lambda key_value: (key_value[1], key_value[0]), nearest.items()))      # switch the order of sources and destinations, then cast to a list
    weight = sum(map(lambda edge: m[edge[0]][edge[1]], list_of_edges))                              # use the edge list to look up the weight in m. Summate the outputs

    return list_of_edges, weight

def main():
    file_name = input("What is the file to use?\n>")
    edge_list, total_weight = prim(read_matrix(file_name))
    print(f'The list of edges in the spanning tree is: {edge_list}')
    print(f'The total weight of the spanning tree is: {total_weight}')
