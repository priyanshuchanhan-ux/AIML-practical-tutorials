LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def winner(board):
    for a,b,c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None

def terminal(board):
    return winner(board) is not None or " " not in board

def search(board, maximizing, prune=False):
    nodes = 0
    def visit(turn, depth, alpha, beta):
        nonlocal nodes
        nodes += 1
        w = winner(board)
        if w == "X": return 10-depth
        if w == "O": return depth-10
        if " " not in board: return 0
        value = float("-inf") if turn else float("inf")
        for i, cell in enumerate(board):
            if cell != " ": continue
            board[i] = "X" if turn else "O"
            score = visit(not turn, depth+1, alpha, beta)
            board[i] = " "
            if turn:
                value = max(value, score)
                alpha = max(alpha, value)
            else:
                value = min(value, score)
                beta = min(beta, value)
            if prune and beta <= alpha: break
        return value
    return visit(maximizing, 0, float("-inf"), float("inf")), nodes

if __name__ == "__main__":
    board = [" "] * 9
    print("Minimax score, nodes:", search(board, True))
    print("Alpha-beta score, nodes:", search(board, True, True))
