LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def winner(board):
    for a,b,c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None

def terminal(board):
    return winner(board) is not None or " " not in board

def minimax(board, maximizing, depth=0):
    w = winner(board)
    if w == "X": return 10-depth
    if w == "O": return depth-10
    if " " not in board: return 0
    scores = []
    for i, cell in enumerate(board):
        if cell == " ":
            board[i] = "X" if maximizing else "O"
            scores.append(minimax(board, not maximizing, depth+1))
            board[i] = " "
    return max(scores) if maximizing else min(scores)

def best_move(board):
    choices = []
    for i, cell in enumerate(board):
        if cell == " ":
            board[i] = "X"
            choices.append((minimax(board, False), i))
            board[i] = " "
    return max(choices)[1] if choices else None

if __name__ == "__main__":
    board = ["O"," "," "," ","X"," "," "," "," "]
    print("Best X move (index):", best_move(board))
