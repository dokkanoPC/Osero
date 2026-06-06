def show_board(board):
    for row in board:
        print(" ".join(row))

def get_flips(board, x, y, player):
    if player == 'B':
        opponent = 'W' 
    else:
        opponent = 'B'
    flips = []#ひっくり返す石の座標を格納するリスト
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            if dx == 0 and dy == 0:
                continue
            nx = x + dx
            ny = y + dy
            line = []  #相手の石をひとまずlineに追加するためのリスト
            while 0 <= nx < 8 and 0 <= ny < 8:
                if board[ny][nx] == opponent:
                    line.append((nx, ny))#相手の石をひとまずlineに追加
                elif board[ny][nx] == player:
                    flips = flips + line#自分の石が見つかったらlineに追加されている相手の石をflipsに追加
                    break
                else:
                    break
                nx = nx + dx
                ny = ny + dy
    return flips

board = [['.' for _ in range(8)] for _ in range(8)]
board[3][3] = 'W'
board[3][4] = 'B'
board[4][3] = 'B'
board[4][4] = 'W'

current_player = 'B'

while True:
    show_board(board)
    print("Current player:", current_player)
    validmove2 = False
    for i in range(8):
        for j in range(8):
            flips = get_flips(board, i, j, current_player)#ひっくり返す石の座標を取得するためにget_flips関数を呼び出す
            if len(flips) != 0:
                validmove = True
                validmove2 = True
                break
    if validmove==False:
        for i in range(8):
            for j in range(8):
                flips = get_flips(board, i, j, current_player)#ひっくり返す石の座標を取得するためにget_flips関数を呼び出す
                if len(flips) != 0:
                    validmove2 = True
                    break
    if validmove==False and validmove2==False:
        print("No valid moves available. Game over.")
        break
    if validmove==False and validmove2==True:
        print("No valid moves available. Skipping turn.")
        if current_player == 'B':
            current_player = 'W'
        else:
            current_player = 'B'
        continue
    text = input("Enter your move (x y): ")
    parts = text.split()
    x = int(parts[0])
    y = int(parts[1])
    validmove = False
    if x < 0 or x >= 8 or y < 0 or y >= 8 or board[y][x] != '.':
        print("Invalid move. Try again.")
        continue

    flips = get_flips(board, x, y, current_player)#ひっくり返す石の座標を取得するためにget_flips関数を呼び出す
    if len(flips) == 0:
        print("Invalid move. Try again.")
        continue

    board[y][x] = current_player
    for fx, fy in flips:#ひっくり返す石の座標を取得するためにget_flips関数を呼び出す
        board[fy][fx] = current_player#ひっくり返す

    if current_player == 'B':#次のプレイヤーを決定する
        current_player = 'W'
    else:
        current_player = 'B'
black_count = 0
white_count = 0
for i in range(8):
    for j in range(8):
        if board[i][j] == 'B':
            black_count += 1
        elif board[i][j] == 'W':
            white_count += 1

print(f"Black stones: {black_count}")
print(f"White stones: {white_count}")
if black_count > white_count:
    print("Black wins!")
elif white_count > black_count:
    print("White wins!")
else:
    print("It's a tie!")