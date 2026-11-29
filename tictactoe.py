class Board:
    def __init__(self):
        self.board = [[0,0,0] for x in range(0, 3)]


    def place(self, position, player_symbol):
        flattened_board = [item for row in self.board for item in row]
        if flattened_board[position] == 0:
            flattened_board[position] = str(player_symbol)
            self.board[0] = flattened_board[0:3]
            self.board[1] = flattened_board[3:6]
            self.board[2] = flattened_board[6:9]
        else:
            return "not valid"

    def check_for_winner(self):
        for row in self.board:
            if len(row) == row.count(row.count(row[0])): #only works for horizontal
                print(f"{row[0]} has won!")
        row1 = self.board[0]
        row2 = self.board[1]
        row3 = self.board[2]

        verticle_zip = zip(row1, row2, row3)

        for verticle in verticle_zip:
            if len(verticle) == verticle.count(verticle[0]):
                print(f"{verticle[0]} has won")


game1 = Board()

game1.place(0, "x")
game1.place(1, "x")
game1.place(2, "x")
print(game1.board)
game1.check_for_winner()
            