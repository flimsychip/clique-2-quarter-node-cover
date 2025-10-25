# *** Imports

from math import floor

from graph import Graph

#   graph_complement(graph_str), where graph_str is a list of edges
# in an undirected, unweighted graph. Returns complement of graph_str
# as a list of edges.
#
from WCBC_utils import graph_complement

#   make_new_node(node_names), where node_names are the node names already
# taken. Returns a new node name in the form Z{idx}, where idx is a postive
# integer. make_new_node returns 'Z1' the first time it's called (assuming 'Z1'
# is not already in node_names), 'Z2' the second, etc.
#
from WCBC_utils import make_new_node

from VfyQuarterNodeCover import VfyQuarterNodeCover

#  ***  Graph definitions:
#
#   A CLIQUE is a subset of the nodes of a graph, such that every
# node in the clique is connected to every other node in the clique
# (that is, the clique is "densely connected".)
# 

#    A Node Cover is a subset of the nodes of graph such that every edge in the
# graph has at least one endpoint in a node in the subset.
# 

#   The COMPLEMENT of a graph g is another graph g', such that if a pair
# of nodes are connected by an edge in g there is no edge between them in
# g'; and if there is no edge between a pair of nodes in g, there is in g'.
# (Nodes with no edges connected to them in g' can be rendered as nodes
# with a loopback edge to themself.)

#  ***  Graph problem definitions
# A Clique instance is g;min_size, where
#     g is an undirected, unweighted graph specified as a white-space delimited
#     sequence of edges.
#
#     min_size is the minimum size for a subset of the nodes in g that form a clique
#
#     'a,b b,c c,a d,e;2' is a positive instance of clique, because clique {a b c} has
#      3 nodes, and 3 > 2
#
#     'a,b b,c c,a d,e;4' is a negative instance of clique, because the graph contains
#      no clique with at least 4 nodes
#
#     'a,b b,c;3' is a negative instance of clique, because the graph contains without
#     the 'c,a' edge the graph contains no clique of size 3.
#     
#   A quarter node cover instance (Qtr_NC) is an unweighted, undirected graph g.
# Note that a maximum node cover size is not needed, since it is implied by the number
# of nodes in the graph.
#
#   A Qtr_NC instance is a positive instance if at most 1/4 the nodes in g cover
# the graph; otherwise, it is a negative instance.
#
#   'a,b a,c a,d' is a positive instance of Qtr_NC, since 1 out of 4 nodes covers the
# g.

#   'a,b a,c' is a negative instance of Qtr_NC, since 1 out of 3 nodes covers the
# g, and 1/3 > 1/4

#   'a,b a,c b,d' is a negative instance of Qtr_NC, since 2 out of 4 nodes cover the
# g ({a,b} or {a,d}, and 2/4 > 1/4


#   Relationship between cliques and node covers:
# Let c be the nodes in a clique in graph g, and let g' be the
# complement of g. Then THE NODES IN g THAT ARE NOT IN c COVER g'.

CQNCv =  'VERBOSE: PolyReduceCliqueToQuarterNodeCover() - '
VERBOSE = True
def printV(text):
    if VERBOSE: print(f'{CQNCv}{text}')

CQNCd =  'VERBOSE: PolyReduceCliqueToQuarterNodeCover() - '
DEV = True
def printD(text):
    if DEV: print(f'{CQNCd}{text}')

neg_Qtr_NC_instance = 'a,b' 

def PolyReduceCliqueToQuarterNodeCover(clique_instance):
    clique_graph_str, clique_size = clique_instance.split(';')
    try:
        clique_size = int(clique_size)
        if clique_size < 2: clique_size //= 0
    except:
        if VERBOSE:
            printV(f'Clique size "{clique_size}" < 2, returning negative Qtr NC instance')
            return neg_Qtr_NC_instance

    g = Graph(clique_graph_str, weighted=False, directed=False)
    nodes = list(g.nodes.keys())
    num_nodes = len(nodes)

    ## ** L1015  Set to the correct transformation of the clique graph
    ## ** L1015  edge list
    Qtr_NC_edge_list = graph_complement(clique_graph_str) ## ** L1015 CHANGE THIS
    new_nodes = []

    ## ** L1015 Calculate the number of new nodes to add for Qtr_NC_instance.
    ## ** L1015 There is one ratio of clique_size to len(nodes) such that no
    ## ** L1015 new nodes are required. Consider starting by finding that ratio.
    ## ** L1015 Derive the formulas for the number of nodes to add when the ratio
    ## ** L1015 is greater than and less than the no-new-nodes ratio. These
    ## ** L1015 formulas have the form: Max_NC <= (len(nodes) + num_new_nodes)/4
    ## ** L1015 where Max_NC is the maximum node cover size in Qtr_NC_instance.
    
    ## ** L1015 ADD CODE TO SET THIS CORRECTLY
    if clique_size / num_nodes == 3/4:
        num_new_nodes = 0                                          # no-new-nodes ratio
    elif clique_size / num_nodes > 3/4:
        num_new_nodes = floor((4 / 3) * clique_size - num_nodes)   # nodes - clique_size + num_new_nodes = (nodes + num_new_nodes) / 4
    else:
        num_new_nodes = 4 * (num_nodes - clique_size) - num_nodes  # nodes - clique_size = (nodes + num_new_nodes) / 4
    
    if num_new_nodes:
        for _ in range(num_new_nodes):
            new_nodes.append(make_new_node(nodes + new_nodes))
    
    ## ** L1015 Configure the new nodes for the Qtr_NC instance
    ## ** L1015 The configuration will differ depending on the
    ## ** L1015 clique_size/len(nodes) ratio
    if num_new_nodes:
        if clique_size / num_nodes > 3/4:                   # config new nodes to be part of the cover by connecting them to all nodes
            for new in new_nodes:
                for old in nodes:
                    Qtr_NC_edge_list.append(f'{new},{old}')
        elif clique_size / num_nodes < 3/4:                 # config new nodes to be island nodes
            for new in new_nodes:
                Qtr_NC_edge_list.append(f'{new},{new}')

    Qtr_NC_instance = ' '.join(Qtr_NC_edge_list)
    
    printV('Quarter node cover instance converted from ' + \
           f'clique instance is "{Qtr_NC_instance}"')

    return Qtr_NC_instance

C = PolyReduceCliqueToQuarterNodeCover

def vfyCliqueViaVfyQtr_NC(clique_instance, S, H):
    clique_graph_str, clique_size =  clique_instance.split(';')
    try:
        clique_size = int(clique_size)
        if clique_size < 1: clique_size = 1//0 #trigger exception
    except:
        printV(f'clique_size "{clique_size}" not a positive integer')
        return 'unsure'
    #
    clique_g = Graph(clique_graph_str, weighted=False, directed=False)
    clique_nodes = list(clique_g.nodes.keys())

    qtr_NC_instance = C(clique_instance)
    qtr_NC_g = Graph(qtr_NC_instance, weighted=False, directed=False)
    if qtr_NC_g == neg_Qtr_NC_instance:
        return 'unsure'
    qtr_NC_nodes = list(qtr_NC_g.nodes.keys())    

    H_clique = H.split()
    H_qtr_NC = [node for node in clique_nodes if not node in H_clique]
    H_qtr_NC = ' '.join(H_qtr_NC)
    if  clique_size >  3 * len(clique_nodes)/4:
        diff_nodes = [node for node in qtr_NC_nodes if not node in clique_nodes]
        H_qtr_NC += ' '
        H_qtr_NC += ' '.join(diff_nodes)

    printV(f'VERBOSE: Hint for Quarter Node Cover verifier to use on converted instance: "{H_qtr_NC}"')
    result = VfyQuarterNodeCover( qtr_NC_instance, S, H_qtr_NC)
    return result

if __name__ == '__main__':
    def test_case(F, I, S, H, expected, num, comment=''):
        err = '** '
        result = F(I, S, H)
        func_name = str(F).split()[1]
        func_call = f'{func_name}("{I}", "{S}", "{H}")'
        if result == expected:
            err = ''
        e = expected
        print(f'{err}test #{num} {func_call}: expected "{e}", received "{result}"')
        print(f'test #{num} Explanation: {comment}\n')
        return num + 1

    F = vfyCliqueViaVfyQtr_NC
    num = 1

    I = 'a,b a,c a,d a,e b,f;z'
    exp = '"z" is not an encoding of a decimal integer'
    num = test_case(F, I, 'yes', 'a f', 'unsure', num, exp)    

    I = 'a,b a,c a,d a,e b,f;1'
    exp = '|clique| must be greater than 1'
    num = test_case(F, I, 'yes', 'a f', 'unsure', num, exp)

    I = 'a,b a,c a,d a,e b,f b,g;2'
    exp = '{a f} is not a clique'
    num = test_case(F, I, 'yes', 'a f', 'unsure', num, exp)

    I = 'a,b b,c a,c d,e;4'
    exp = '|{a b c}| < 4'
    num = test_case(F, I, 'yes', 'a b c', 'unsure', num, exp)

    I = 'a,b b,c a,c d,e;3'
    exp = '{a b e} is not a clique'
    num = test_case(F, I, 'yes', 'a b e', 'unsure', num, exp)

    I = 'a,b b,c a,c d,e;2'
    exp = '{a d} is not a clique'
    num = test_case(F, I, 'yes', 'a d', 'unsure', num, exp)

    I = 'a,b b,c a,c d,e;3'
    exp = '{a b c} is a clique'
    num = test_case(F, I, 'yes', 'a b c', 'correct', num, exp)

    I = 'a,b b,c a,c d,e;2'
    exp = '{a b c} is a clique'
    num = test_case(F, I, 'yes', 'a b c', 'correct', num, exp)

    I = 'a,b b,c a,c d,a d,b d,c;2'
    exp = '{a b c d} is a clique'
    num = test_case(F, I, 'yes', 'a b c d', 'correct', num, exp)    

    I = 'a,b b,c a,c d,a d,b d,c e,a e,b e,c e,d;2'
    exp = '{a b c d e} is a clique'
    num = test_case(F, I, 'yes', 'a b c d e', 'correct', num, exp)    

    exp = '{a b c} is a clique'
    num = test_case(F, I, 'yes', 'a b c', 'correct', num, exp)    

    I = 'a,b b,c a,c d,a d,b d,c e,a e,b e,c e,d f,g h,i;2'
    exp = '{a b} is a clique'
    num = test_case(F, I, 'yes', 'a b', 'correct', num, exp)    

    I = 'a,b a,c a,d b,c b,d c,d;4'
    exp = '{a b c d} is a clique'
    num = test_case(F, I, 'yes', 'a b c d', 'correct', num, exp)        

    # Actually contains a clique of size 4, although 3 is the minimum    
    I = 'a,b a,c a,d b,c b,d c,d;3'
    exp = '{a b c } is a clique'
    num = test_case(F, I, 'yes', 'a b c', 'correct', num, exp)        
    
    I = 'a,b a,c a,d a,e a,f a,g  b,c b,d b,e b,f b,g  c,d c,e c,f ' +\
        'c,g  d,e d,f d,g  e,f e,g f,g g,h ;7'
    exp = '{a b c d e f g} is a clique'
    num = test_case(F, I, 'yes', 'a b c d e f g', 'correct', num, exp)        

    # Actually contains a clique of size 8, although 7 is the minimum
    I = 'a,b a,c a,d a,e a,f a,g a,h b,c b,d b,e b,f b,g b,h  c,d c,e c,f ' +\
        'c,g c,h  d,e d,f d,g d,h  e,f e,g e,h f,g f,h g,h ;7'
    exp = '{a b c d e f g} is a clique'
    num = test_case(F, I, 'yes', 'a b c d e f g', 'correct', num, exp)        

    I = 'a,b a,c a,d a,e a,f a,g a,h b,c b,d b,e b,f b,g b,h  c,d c,e c,f ' +\
        'c,g c,h  d,e d,f d,g d,h  e,f e,g e,h f,g f,h g,h ;8'
    exp = '{a b c d e f g} is a clique'
    num = test_case(F, I, 'yes', 'a b c d e f g h', 'correct', num, exp)        

    # additional test cases

    # < 3/4: CS is 8, actual CS is 7, - > -
    I = 'a,b a,c a,d a,e a,f a,g  b,c b,d b,e b,f b,g  c,d c,e c,f c,g  d,e d,f d,g  e,f e,g f,g g,h  i,j k,l ;8'
    exp = '|{a b c d e f g}| < 8'
    num = test_case(F, I, 'yes', 'a b c d e f g', 'unsure', num, exp)

    # < 3/4: CS is 8, actual CS is 8, + > + (DANGER CASE)
    I = 'a,b a,c a,d a,e a,f a,g a,h b,c b,d b,e b,f b,g b,h  c,d c,e c,f c,g c,h  d,e d,f d,g d,h  e,f e,g e,h f,g f,h g,h  i,j k,l ;8'
    exp = '{a b c d e f g h} is a clique (danger here is mapping positive to negative)'
    num = test_case(F, I, 'yes', 'a b c d e f g h', 'correct', num, exp)

    # < 3/4: CS is 8, actual CS is 9, + > +
    I = 'a,b a,c a,d a,e a,f a,g a,h b,c b,d b,e b,f b,g b,h  c,d c,e c,f c,g c,h  d,e d,f d,g d,h  e,f e,g e,h f,g f,h g,h ' + \
        'i,a i,b i,c i,d i,e i,f i,g i,h  j,k l,a ;8'
    exp = '{a b c d e f g h i} is a clique'
    num = test_case(F, I, 'yes', 'a b c d e f g h i', 'correct', num, exp)

    # > 3/4: CS is 10, actual CS is 9, - > - (DANGER CASE)
    I = 'a,b a,c a,d a,e a,f a,g a,h b,c b,d b,e b,f b,g b,h  c,d c,e c,f c,g c,h  d,e d,f d,g d,h  e,f e,g e,h f,g f,h g,h ' + \
        'i,a i,b i,c i,d i,e i,f i,g i,h  j,k l,a ;10'
    exp = '|{a b c d e f g h i}| < 10 (danger here is mapping negative to positive)'
    num = test_case(F, I, 'yes', 'a b c d e f g h i', 'unsure', num, exp)

    # > 3/4: CS is 10, actual CS is 10, + > +
    I = 'a,b a,c a,d a,e a,f a,g a,h b,c b,d b,e b,f b,g b,h  c,d c,e c,f c,g c,h  d,e d,f d,g d,h  e,f e,g e,h f,g f,h g,h ' + \
        'i,a i,b i,c i,d i,e i,f i,g i,h  j,a j,b j,c j,d j,e j,f j,g j,h j,i  k,l ;10'
    exp = '{a b c d e f g h i j} is a clique'
    num = test_case(F, I, 'yes', 'a b c d e f g h i j', 'correct', num, exp)

    # > 3/4: CS is 10, actual CS is 11, + > +
    I = 'a,b a,c a,d a,e a,f a,g a,h b,c b,d b,e b,f b,g b,h  c,d c,e c,f c,g c,h  d,e d,f d,g d,h  e,f e,g e,h f,g f,h g,h ' + \
        'i,a i,b i,c i,d i,e i,f i,g i,h  j,a j,b j,c j,d j,e j,f j,g j,h j,i  k,a k,b k,c k,d k,e k,f k,g k,h k,i k,j  l,a ;10'
    exp = '{a b c d e f g h i j k} is a clique'
    num = test_case(F, I, 'yes', 'a b c d e f g h i j k', 'correct', num, exp)
