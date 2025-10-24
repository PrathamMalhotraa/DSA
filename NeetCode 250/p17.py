def isValidSudoku(board):
    hash_box = {
        0: [],
        1: [],
        2: [],
        3: [],
        4: [],
        5: [],
        6: [],
        7: [],
        8: []

    }
    hash_row = {
        0: [],
        1: [],
        2: [],
        3: [],
        4: [],
        5: [],
        6: [],
        7: [],
        8: []

    }
    hash_col = {
        0: [],
        1: [],
        2: [],
        3: [],
        4: [],
        5: [],
        6: [],
        7: [],
        8: []

    }
    
    for row in range(9):
        for col in range(9):
            box_index = (row // 3) * 3 + (col // 3)
            
            #check if value exist in hash map
            if board[row][col] == '.':
                continue
            if board[row][col] in hash_row[row] or  board[row][col] in hash_col[col] or board[row][col] in hash_box[box_index]:
                return False
            else:
                hash_row[row].append(board[row][col])
                hash_col[col].append(board[row][col])
                hash_box[box_index].append(board[row][col])
    return True
                

print(isValidSudoku(
    [["1","2",".",".","3",".",".",".","."],
 ["4",".",".","5",".",".",".",".","."],
 [".","9","1",".",".",".",".",".","3"],
 ["5",".",".",".","6",".",".",".","4"],
 [".",".",".","8",".","3",".",".","5"],
 ["7",".",".",".","2",".",".",".","6"],
 [".",".",".",".",".",".","2",".","."],
 [".",".",".","4","1","9",".",".","8"],
 [".",".",".",".","8",".",".","7","9"]]
))
