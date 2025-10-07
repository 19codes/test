class node:
    def __init__(self, name, children=None, value=None):
        self.name = name
        self.children = children if children is not None else []
        self.value = value

def alpha_beta_pruning(node, depth, alpha, beta, maximizer=False):
    if depth == 0 or node.value is not None:
        return node.value
    if maximizer:
        max_eval = -10000.00
        for child in node.children:
            eval = alpha_beta_pruning(child, depth-1, alpha, beta, False)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = 10000.00
        for child in node.children:
            eval = alpha_beta_pruning(child, depth-1, alpha, beta, True)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval


D = node('D', value=3)
E = node('E', value=5)
F = node('F', value=6)
G = node('G', value=9)
H = node('H', value=1)
I = node('I', value=2)

B = node('B', children=[D, E, F])
C = node('C', children=[G, H, I])
A = node('A', children=[B, C])
alpha = -10000.00
beta = 10000.00
depth = 3
optimal_val = alpha_beta_pruning(A, depth, alpha, beta, True)
print(f"optimal value 1 st game state: {optimal_val}")
W = node('W', value=4)
X = node('X', value=3)
Y = node('Y', value=6)
Z = node('Z', value=2)
L = node('L', value=2)
M = node('M', value=1)
N = node('N', value=9)
O = node('O', value=5)

S = node('S', children=[W, X])
T = node('T', children=[Y, Z])
U = node('U', children=[L, M])
V = node('V', children=[N, O])
Q = node('Q', children=[S, T])
R = node('R', children=[U, V])
P = node('P', children=[Q, R])
alpha = -10000.00
beta = 10000.00
depth = 4
optimal_val = alpha_beta_pruning(P, depth, alpha, beta, True)
print(f"optimal value 2nd game state: {optimal_val}")