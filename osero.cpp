#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
void ShowBoard(const std::vector<std::vector<char>>& board) {
  int size = board.size();
  for (int i = 0; i < size; ++i) {
    int row = board[i].size();
    for (int j = 0; j < row; ++j) {
      std::cout << board[i][j] << " ";
    }
    std::cout << std::endl;
  }
}
int main() {
  std::vector<std::vector<char>> board(8, std::vector<char>(8, '.'));
  board[3][3] = 'W';
  board[3][4] = 'B';
  board[4][3] = 'B';
  board[4][4] = 'W';
  char currentPlayer = 'B';
  while (true) {
    ShowBoard(board);
    std::cout << "Current player: " << currentPlayer << std::endl;
    int x, y;
    std::cout << "Enter your move (x y): ";
    std::cin >> x >> y;
    if (x < 0 || x >= 8 || y < 0 || y >= 8 || board[y][x] != '.') {
      std::cout << "Invalid move. Try again." << std::endl;
      continue;
    }
    // Check for valid move and flip pieces
    bool validMove = false;
    for (int dx = -1; dx <= 1; ++dx) {
      for (int dy = -1; dy <= 1; ++dy) {
        if (dx == 0 && dy == 0) {
          continue;
        }
        int nx = x + dx;
        int ny = y + dy;
        bool hasOpponentPiece = false;
        while (nx >= 0 && nx < 8 && ny >= 0 && ny < 8) {
          if (board[ny][nx] == '.') {
            break;
          } else if (board[ny][nx] != currentPlayer) {
            hasOpponentPiece = true;
          } else if (board[ny][nx] == currentPlayer) {
            if (hasOpponentPiece) {
              validMove = true;
              // Flip pieces
              int flipX = x + dx;
              int flipY = y + dy;
              while (flipX != nx || flipY != ny) {
                board[flipY][flipX] = currentPlayer;
                flipX += dx;
                flipY += dy;
              }
            }
            break;
          }
          nx += dx;
          ny += dy;
        }
      }
    }
    if (validMove == false) {
      std::cout << "Invalid move. Try again." << std::endl;
      continue;
    }

    board[y][x] = currentPlayer;
    // Switch players
    if (currentPlayer == 'B') {
      currentPlayer = 'W';
    } else {
      currentPlayer = 'B';
    }
  }
}
