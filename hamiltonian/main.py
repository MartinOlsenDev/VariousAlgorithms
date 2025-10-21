import numpy as np

def readMatrix(inputfilename):
    f = open(inputfilename, 'r')
    n = int(f.readline().strip())
    rest = f.read().strip().split()
    adjMat = np.array([int(x) for x in rest]).reshape(n, n)
    return adjMat


def isPromising(i, c, v, g):
    """
    Determines whether or not the current state can lead
        to a Hamilton circuit

        PRE:
            i is the index in c where vertex v would be placed
            c is the current list of vertices in the circuit
            v is the vertex being considered
            g is the adjacency matrix of the graph

        POST:
            Returns TRUE if and only if v is not already in c
            AND v is adjacent to the last vertex in c.
    """
    previous_vertex = c[i-1]
    is_v_in_c = v in c
    is_v_properly_adjacent = (g[v][previous_vertex] == 1)

    predicate = is_v_properly_adjacent and not is_v_in_c

    return predicate

def examineNode(i, c, g):
    ''' Examines all the children of the current node.

        PRE: i is the index in c where the next vertex will be placed
             c is the current list of vertices in the circuit
             g is the adjacency matrix of the graph

        POST: All the Hamilton circuits starting at vertex 0 in the given graph
              have been printed.
    '''
    # FOR each vertex except 0
    for v in range(1, len(g)):
        # Check to see if putting that vertex in index i is promising
        if isPromising(i, c, v, g):
            # If it is promising check to see if it is a solution and if so
            #  print it
            
            # add to the final solution for checking
            c[i] = v
            i += 1

            # if i == len(g), then our list of included has equal size the vertex count,
            # and because our predicate establishes that no duplicates occur,
            # then it must be that all members of g are in c;
            # and we show that a connection exists between the last vertex and the first
            if i == len(g) and g[v][c[0]] == 1:
                print(c)
            # If it is promising but not the last vertex, examine its children
            else:
                examineNode(i, c, g)

            i -= 1
            c[i] = 0  # remove the change that was made to the list for the recursion's sake

