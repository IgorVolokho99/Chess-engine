"""Модуль, содержащий реализацию шахматных фигур."""

from typing import TYPE_CHECKING

from src.chess_core.coord import Coord, CoordCastling, CoordWithTransform
from src.chess_core.enums import Color, FigureType

if TYPE_CHECKING:
    from src.chess_core.fen_state import FenState

from_char_to_figure = {
    "K": FigureType.king,
    "k": FigureType.king,
    "Q": FigureType.queen,
    "q": FigureType.queen,
    "R": FigureType.rook,
    "r": FigureType.rook,
    "B": FigureType.bishop,
    "b": FigureType.bishop,
    "N": FigureType.knight,
    "n": FigureType.knight,
    "P": FigureType.pawn,
    "p": FigureType.pawn,
}
BOARD_SIZE = 8
WHITE_PAWN_START_RANK = BOARD_SIZE - 2
BLACK_PAWN_START_RANK = 1
WHITE_PROMOTION_RANK = 0
BLACK_PROMOTION_RANK = BOARD_SIZE - 1


class Figure:
    """Реализация шахматной фигуры."""

    def __init__(self, char: str, coord: Coord) -> None:
        """Initialize a figure from its FEN character and board coordinate."""
        self.type_of_figure = from_char_to_figure[char]
        self.char = char
        self.color = Color.white if char.isupper() else Color.black
        self.coord = coord
        self.possible_moves = []

    def generate_move(
        self,
        board: list[list],
        coord_of_king: Coord,
        fen_state: FenState,
    ) -> None:
        """Populate the legal moves available to this figure."""
        my_case = self.color == Color.white
        match self.type_of_figure:
            case FigureType.rook:
                # DOWN
                for changed_y in range(self.coord.y + 1, BOARD_SIZE):
                    cell = board[changed_y][self.coord.x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[changed_y][self.coord.x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(
                                    Coord(changed_y, self.coord.x),
                                )

                            board[self.coord.y][self.coord.x] = self.char
                            board[changed_y][self.coord.x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[changed_y][self.coord.x] = self.char
                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(changed_y, self.coord.x))
                        board[self.coord.y][self.coord.x] = self.char
                        board[changed_y][self.coord.x] = cell

                # UP
                for changed_y in range(self.coord.y - 1, -1, -1):
                    cell = board[changed_y][self.coord.x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[changed_y][self.coord.x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(
                                    Coord(changed_y, self.coord.x),
                                )

                            board[self.coord.y][self.coord.x] = self.char
                            board[changed_y][self.coord.x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[changed_y][self.coord.x] = self.char
                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(changed_y, self.coord.x))
                        board[self.coord.y][self.coord.x] = self.char
                        board[changed_y][self.coord.x] = cell

                # RIGHT
                for changed_x in range(self.coord.x + 1, BOARD_SIZE):
                    cell = board[self.coord.y][changed_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[self.coord.y][changed_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(
                                    Coord(self.coord.y, changed_x),
                                )

                            board[self.coord.y][self.coord.x] = self.char
                            board[self.coord.y][changed_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[self.coord.y][changed_x] = self.char
                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(self.coord.y, changed_x))
                        board[self.coord.y][self.coord.x] = self.char
                        board[self.coord.y][changed_x] = cell

                # LEFT
                for changed_x in range(self.coord.x - 1, -1, -1):
                    cell = board[self.coord.y][changed_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[self.coord.y][changed_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(
                                    Coord(self.coord.y, changed_x),
                                )

                            board[self.coord.y][self.coord.x] = self.char
                            board[self.coord.y][changed_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[self.coord.y][changed_x] = self.char
                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(self.coord.y, changed_x))
                        board[self.coord.y][self.coord.x] = self.char
                        board[self.coord.y][changed_x] = cell

            case FigureType.bishop:
                start_y = self.coord.y + 1
                start_x = self.coord.x + 1
                while start_y < BOARD_SIZE and start_x < BOARD_SIZE:
                    cell = board[start_y][start_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[start_y][start_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(Coord(start_y, start_x))

                            board[self.coord.y][self.coord.x] = self.char
                            board[start_y][start_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[start_y][start_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(start_y, start_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[start_y][start_x] = cell
                    start_y += 1
                    start_x += 1

                start_y = self.coord.y + 1
                start_x = self.coord.x - 1
                while start_y < BOARD_SIZE and start_x >= 0:
                    cell = board[start_y][start_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[start_y][start_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(Coord(start_y, start_x))

                            board[self.coord.y][self.coord.x] = self.char
                            board[start_y][start_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[start_y][start_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(start_y, start_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[start_y][start_x] = cell
                    start_y += 1
                    start_x -= 1

                start_y = self.coord.y - 1
                start_x = self.coord.x + 1
                while start_y >= 0 and start_x < BOARD_SIZE:
                    cell = board[start_y][start_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[start_y][start_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(Coord(start_y, start_x))

                            board[self.coord.y][self.coord.x] = self.char
                            board[start_y][start_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[start_y][start_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(start_y, start_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[start_y][start_x] = cell
                    start_y -= 1
                    start_x += 1

                start_y = self.coord.y - 1
                start_x = self.coord.x - 1
                while start_y >= 0 and start_x >= 0:
                    cell = board[start_y][start_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[start_y][start_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(Coord(start_y, start_x))

                            board[self.coord.y][self.coord.x] = self.char
                            board[start_y][start_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[start_y][start_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(start_y, start_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[start_y][start_x] = cell
                    start_y -= 1
                    start_x -= 1

            case FigureType.queen:
                # DOWN
                for changed_y in range(self.coord.y + 1, BOARD_SIZE):
                    cell = board[changed_y][self.coord.x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[changed_y][self.coord.x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(
                                    Coord(changed_y, self.coord.x),
                                )

                            board[self.coord.y][self.coord.x] = self.char
                            board[changed_y][self.coord.x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[changed_y][self.coord.x] = self.char
                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(changed_y, self.coord.x))
                        board[self.coord.y][self.coord.x] = self.char
                        board[changed_y][self.coord.x] = cell

                # UP
                for changed_y in range(self.coord.y - 1, -1, -1):
                    cell = board[changed_y][self.coord.x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[changed_y][self.coord.x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(
                                    Coord(changed_y, self.coord.x),
                                )

                            board[self.coord.y][self.coord.x] = self.char
                            board[changed_y][self.coord.x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[changed_y][self.coord.x] = self.char
                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(changed_y, self.coord.x))
                        board[self.coord.y][self.coord.x] = self.char
                        board[changed_y][self.coord.x] = cell

                # RIGHT
                for changed_x in range(self.coord.x + 1, BOARD_SIZE):
                    cell = board[self.coord.y][changed_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[self.coord.y][changed_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(
                                    Coord(self.coord.y, changed_x),
                                )

                            board[self.coord.y][self.coord.x] = self.char
                            board[self.coord.y][self.coord.x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[self.coord.y][changed_x] = self.char
                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(self.coord.y, changed_x))
                        board[self.coord.y][self.coord.x] = self.char
                        board[self.coord.y][changed_x] = cell

                # LEFT
                for changed_x in range(self.coord.x - 1, -1, -1):
                    cell = board[self.coord.y][changed_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[self.coord.y][changed_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(
                                    Coord(self.coord.y, changed_x),
                                )

                            board[self.coord.y][self.coord.x] = self.char
                            board[self.coord.y][self.coord.x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[self.coord.y][changed_x] = self.char
                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(self.coord.y, changed_x))
                        board[self.coord.y][self.coord.x] = self.char
                        board[self.coord.y][changed_x] = cell

                start_y = self.coord.y + 1
                start_x = self.coord.x + 1
                while start_y < BOARD_SIZE and start_x < BOARD_SIZE:
                    cell = board[start_y][start_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[start_y][start_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(Coord(start_y, start_x))

                            board[self.coord.y][self.coord.x] = self.char
                            board[start_y][start_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[start_y][start_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(start_y, start_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[start_y][start_x] = cell
                    start_y += 1
                    start_x += 1

                start_y = self.coord.y + 1
                start_x = self.coord.x - 1
                while start_y < BOARD_SIZE and start_x >= 0:
                    cell = board[start_y][start_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[start_y][start_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(Coord(start_y, start_x))

                            board[self.coord.y][self.coord.x] = self.char
                            board[start_y][start_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[start_y][start_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(start_y, start_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[start_y][start_x] = cell
                    start_y += 1
                    start_x -= 1

                start_y = self.coord.y - 1
                start_x = self.coord.x + 1
                while start_y >= 0 and start_x < BOARD_SIZE:
                    cell = board[start_y][start_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[start_y][start_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(Coord(start_y, start_x))

                            board[self.coord.y][self.coord.x] = self.char
                            board[start_y][start_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[start_y][start_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(start_y, start_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[start_y][start_x] = cell
                    start_y -= 1
                    start_x += 1

                start_y = self.coord.y - 1
                start_x = self.coord.x - 1
                while start_y >= 0 and start_x >= 0:
                    cell = board[start_y][start_x]
                    if cell != "-":
                        if cell.isupper() == my_case:
                            break
                        if cell.isupper() != my_case:
                            board[self.coord.y][self.coord.x] = "-"
                            board[start_y][start_x] = self.char

                            if not self.check_to_king(board, coord_of_king, self.color):
                                self.possible_moves.append(Coord(start_y, start_x))

                            board[self.coord.y][self.coord.x] = self.char
                            board[start_y][start_x] = cell
                            break
                    else:
                        board[self.coord.y][self.coord.x] = "-"
                        board[start_y][start_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(start_y, start_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[start_y][start_x] = cell
                    start_y -= 1
                    start_x -= 1

            case FigureType.knight:
                knight_y, knight_x = self.coord.y + 2, self.coord.x + 1
                if knight_y < BOARD_SIZE and knight_x < BOARD_SIZE:
                    cell = board[knight_y][knight_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[knight_y][knight_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(knight_y, knight_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[knight_y][knight_x] = cell

                knight_y, knight_x = self.coord.y + 1, self.coord.x + 2
                if knight_y < BOARD_SIZE and knight_x < BOARD_SIZE:
                    cell = board[knight_y][knight_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[knight_y][knight_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(knight_y, knight_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[knight_y][knight_x] = cell

                knight_y, knight_x = self.coord.y + 1, self.coord.x - 2
                if knight_y < BOARD_SIZE and knight_x >= 0:
                    cell = board[knight_y][knight_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[knight_y][knight_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(knight_y, knight_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[knight_y][knight_x] = cell

                knight_y, knight_x = self.coord.y - 1, self.coord.x + 2
                if knight_y >= 0 and knight_x < BOARD_SIZE:
                    cell = board[knight_y][knight_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[knight_y][knight_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(knight_y, knight_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[knight_y][knight_x] = cell

                knight_y, knight_x = self.coord.y - 1, self.coord.x - 2
                if knight_y >= 0 and knight_x >= 0:
                    cell = board[knight_y][knight_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[knight_y][knight_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(knight_y, knight_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[knight_y][knight_x] = cell

                knight_y, knight_x = self.coord.y + 2, self.coord.x - 1
                if knight_y < BOARD_SIZE and knight_x >= 0:
                    cell = board[knight_y][knight_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[knight_y][knight_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(knight_y, knight_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[knight_y][knight_x] = cell

                knight_y, knight_x = self.coord.y - 2, self.coord.x + 1
                if knight_y >= 0 and knight_x < BOARD_SIZE:
                    cell = board[knight_y][knight_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[knight_y][knight_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(knight_y, knight_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[knight_y][knight_x] = cell

                knight_y, knight_x = self.coord.y - 2, self.coord.x - 1
                if knight_y >= 0 and knight_x >= 0:
                    cell = board[knight_y][knight_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[knight_y][knight_x] = self.char

                        if not self.check_to_king(board, coord_of_king, self.color):
                            self.possible_moves.append(Coord(knight_y, knight_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[knight_y][knight_x] = cell

            case FigureType.pawn:
                self._generate_en_passant(board, coord_of_king, fen_state)
                if self.color is Color.white:
                    # left up
                    move_y, move_x = self.coord.y - 1, self.coord.x - 1
                    if 0 <= move_y < BOARD_SIZE and 0 <= move_x < BOARD_SIZE:
                        cell = board[move_y][move_x]
                        if cell.isupper() != self.char.isupper() and cell != "-":
                            board[self.coord.y][self.coord.x] = "-"
                            board[move_y][move_x] = self.char
                            if not self.check_to_king(board, coord_of_king, self.color):
                                if move_y == WHITE_PROMOTION_RANK:
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "Q"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "R"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "B"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "N"),
                                    )
                                else:
                                    self.possible_moves.append(Coord(move_y, move_x))
                            board[self.coord.y][self.coord.x] = self.char
                            board[move_y][move_x] = cell
                    # right up
                    move_y, move_x = self.coord.y - 1, self.coord.x + 1
                    if 0 <= move_y < BOARD_SIZE and 0 <= move_x < BOARD_SIZE:
                        cell = board[move_y][move_x]
                        if cell.isupper() != self.char.isupper() and cell != "-":
                            board[self.coord.y][self.coord.x] = "-"
                            board[move_y][move_x] = self.char
                            if not self.check_to_king(board, coord_of_king, self.color):
                                if move_y == WHITE_PROMOTION_RANK:
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "Q"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "R"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "B"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "N"),
                                    )
                                else:
                                    self.possible_moves.append(Coord(move_y, move_x))
                            board[self.coord.y][self.coord.x] = self.char
                            board[move_y][move_x] = cell
                    move_y, move_x = self.coord.y - 1, self.coord.x
                    if 0 <= move_y < BOARD_SIZE and 0 <= move_x < BOARD_SIZE:
                        cell = board[move_y][move_x]
                        if cell == "-":
                            board[self.coord.y][self.coord.x] = "-"
                            board[move_y][move_x] = self.char
                            if not self.check_to_king(board, coord_of_king, self.color):
                                if move_y == WHITE_PROMOTION_RANK:
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "Q"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "R"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "B"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "N"),
                                    )
                                else:
                                    self.possible_moves.append(Coord(move_y, move_x))
                            board[self.coord.y][self.coord.x] = self.char
                            board[move_y][move_x] = cell
                            if self.coord.y == WHITE_PAWN_START_RANK:
                                move_y, move_x = self.coord.y - 2, self.coord.x
                                cell = board[move_y][move_x]
                                if cell == "-":
                                    board[self.coord.y][self.coord.x] = "-"
                                    board[move_y][move_x] = self.char
                                    if not self.check_to_king(
                                        board,
                                        coord_of_king,
                                        self.color,
                                    ):
                                        self.possible_moves.append(
                                            Coord(move_y, move_x),
                                        )
                                    board[self.coord.y][self.coord.x] = self.char
                                    board[move_y][move_x] = cell
                else:
                    # left down
                    move_y, move_x = self.coord.y + 1, self.coord.x - 1
                    if 0 <= move_y < BOARD_SIZE and 0 <= move_x < BOARD_SIZE:
                        cell = board[move_y][move_x]
                        if cell.isupper() != self.char.isupper() and cell != "-":
                            board[self.coord.y][self.coord.x] = "-"
                            board[move_y][move_x] = self.char
                            if not self.check_to_king(board, coord_of_king, self.color):
                                if move_y == BLACK_PROMOTION_RANK:
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "Q"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "R"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "B"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "N"),
                                    )
                                else:
                                    self.possible_moves.append(Coord(move_y, move_x))
                            board[self.coord.y][self.coord.x] = self.char
                            board[move_y][move_x] = cell
                    # right down
                    move_y, move_x = self.coord.y + 1, self.coord.x + 1
                    if 0 <= move_y < BOARD_SIZE and 0 <= move_x < BOARD_SIZE:
                        cell = board[move_y][move_x]
                        if cell.isupper() != self.char.isupper() and cell != "-":
                            board[self.coord.y][self.coord.x] = "-"
                            board[move_y][move_x] = self.char
                            if not self.check_to_king(board, coord_of_king, self.color):
                                if move_y == BLACK_PROMOTION_RANK:
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "Q"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "R"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "B"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "N"),
                                    )
                                else:
                                    self.possible_moves.append(Coord(move_y, move_x))
                            board[self.coord.y][self.coord.x] = self.char
                            board[move_y][move_x] = cell
                    move_y, move_x = self.coord.y + 1, self.coord.x
                    if 0 <= move_y < BOARD_SIZE and 0 <= move_x < BOARD_SIZE:
                        cell = board[move_y][move_x]
                        if cell == "-":
                            board[self.coord.y][self.coord.x] = "-"
                            board[move_y][move_x] = self.char
                            if not self.check_to_king(board, coord_of_king, self.color):
                                if move_y == BLACK_PROMOTION_RANK:
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "Q"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "R"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "B"),
                                    )
                                    self.possible_moves.append(
                                        CoordWithTransform(move_y, move_x, "N"),
                                    )
                                else:
                                    self.possible_moves.append(Coord(move_y, move_x))
                            board[self.coord.y][self.coord.x] = self.char
                            board[move_y][move_x] = cell
                            if self.coord.y == BLACK_PAWN_START_RANK:
                                move_y, move_x = self.coord.y + 2, self.coord.x
                                cell = board[move_y][move_x]
                                if cell == "-":
                                    board[self.coord.y][self.coord.x] = "-"
                                    board[move_y][move_x] = self.char
                                    if not self.check_to_king(
                                        board,
                                        coord_of_king,
                                        self.color,
                                    ):
                                        self.possible_moves.append(
                                            Coord(move_y, move_x),
                                        )
                                    board[self.coord.y][self.coord.x] = self.char
                                    board[move_y][move_x] = cell
            case FigureType.king:
                # KING PART
                king_y, king_x = self.coord.y + 1, self.coord.x + 1
                if king_y < BOARD_SIZE and king_x < BOARD_SIZE:
                    cell = board[king_y][king_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell.upper() == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[king_y][king_x] = self.char

                        if not self.check_to_king(
                            board,
                            Coord(king_y, king_x),
                            self.color,
                        ):
                            self.possible_moves.append(Coord(king_y, king_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[king_y][king_x] = cell

                king_y, king_x = self.coord.y - 1, self.coord.x + 1
                if king_y >= 0 and king_x < BOARD_SIZE:
                    cell = board[king_y][king_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell.upper() == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[king_y][king_x] = self.char

                        if not self.check_to_king(
                            board,
                            Coord(king_y, king_x),
                            self.color,
                        ):
                            self.possible_moves.append(Coord(king_y, king_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[king_y][king_x] = cell

                king_y, king_x = self.coord.y + 1, self.coord.x - 1
                if king_y < BOARD_SIZE and king_x >= 0:
                    cell = board[king_y][king_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell.upper() == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[king_y][king_x] = self.char

                        if not self.check_to_king(
                            board,
                            Coord(king_y, king_x),
                            self.color,
                        ):
                            self.possible_moves.append(Coord(king_y, king_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[king_y][king_x] = cell

                king_y, king_x = self.coord.y - 1, self.coord.x - 1
                if king_y >= 0 and king_x >= 0:
                    cell = board[king_y][king_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell.upper() == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[king_y][king_x] = self.char

                        if not self.check_to_king(
                            board,
                            Coord(king_y, king_x),
                            self.color,
                        ):
                            self.possible_moves.append(Coord(king_y, king_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[king_y][king_x] = cell

                king_y, king_x = self.coord.y, self.coord.x - 1
                if king_x >= 0:
                    cell = board[king_y][king_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell.upper() == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[king_y][king_x] = self.char

                        if not self.check_to_king(
                            board,
                            Coord(king_y, king_x),
                            self.color,
                        ):
                            self.possible_moves.append(Coord(king_y, king_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[king_y][king_x] = cell

                king_y, king_x = self.coord.y, self.coord.x + 1
                if king_x < BOARD_SIZE:
                    cell = board[king_y][king_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell.upper() == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[king_y][king_x] = self.char

                        if not self.check_to_king(
                            board,
                            Coord(king_y, king_x),
                            self.color,
                        ):
                            self.possible_moves.append(Coord(king_y, king_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[king_y][king_x] = cell

                king_y, king_x = self.coord.y - 1, self.coord.x
                if king_y >= 0:
                    cell = board[king_y][king_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell.upper() == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[king_y][king_x] = self.char

                        if not self.check_to_king(
                            board,
                            Coord(king_y, king_x),
                            self.color,
                        ):
                            self.possible_moves.append(Coord(king_y, king_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[king_y][king_x] = cell

                king_y, king_x = self.coord.y + 1, self.coord.x
                if king_y < BOARD_SIZE:
                    cell = board[king_y][king_x]
                    if (
                        cell.isupper() != board[self.coord.y][self.coord.x].isupper()
                        or cell.upper() == "-"
                    ):
                        board[self.coord.y][self.coord.x] = "-"
                        board[king_y][king_x] = self.char

                        if not self.check_to_king(
                            board,
                            Coord(king_y, king_x),
                            self.color,
                        ):
                            self.possible_moves.append(Coord(king_y, king_x))

                        board[self.coord.y][self.coord.x] = self.char
                        board[king_y][king_x] = cell

                self._generate_castling_moves(board, fen_state)

    def _generate_en_passant(
        self,
        board: list[list],
        coord_of_king: Coord,
        fen_state: FenState,
    ) -> None:
        """Add an en passant capture if the resulting board keeps the king safe."""
        target = fen_state.en_passant_cell
        white = self.color is Color.white
        capture_rank = BLACK_PAWN_START_RANK + 2 if white else WHITE_PAWN_START_RANK - 2
        direction = -1 if white else 1
        enemy_pawn = "p" if white else "P"
        origin = self.coord
        if (
            target is None
            or origin.y != capture_rank
            or target.y != origin.y + direction
            or abs(target.x - origin.x) != 1
            or board[target.y][target.x] != "-"
            or board[origin.y][target.x] != enemy_pawn
        ):
            return

        trial = board.copy()
        trial[origin.y] = board[origin.y].copy()
        trial[target.y] = board[target.y].copy()
        trial[origin.y][origin.x] = "-"
        trial[origin.y][target.x] = "-"
        trial[target.y][target.x] = self.char
        if not self.check_to_king(trial, coord_of_king, self.color):
            self.possible_moves.append(target)

    def _generate_castling_moves(
        self,
        board: list[list],
        fen_state: FenState,
    ) -> None:
        """Add castling moves when the rook, path, and king are eligible."""
        white = self.color is Color.white
        rank = BOARD_SIZE - 1 if white else 0
        if self.coord != Coord(rank, 4):
            return
        if self.check_to_king(board, self.coord, self.color):
            return

        rook = "R" if white else "r"
        sides = (
            (fen_state.white_long_castling, fen_state.white_short_castling)
            if white
            else (fen_state.black_long_castling, fen_state.black_short_castling)
        )
        for allowed, rook_file, transit, destination, flag in (
            (sides[0], 0, 3, 2, "Q"),
            (sides[1], 7, 5, 6, "K"),
        ):
            if not allowed or board[rank][rook_file] != rook:
                continue
            start, end = sorted((rook_file, self.coord.x))
            if any(board[rank][file] != "-" for file in range(start + 1, end)):
                continue

            trial = board.copy()
            trial[rank] = board[rank].copy()
            trial[rank][self.coord.x] = "-"
            trial[rank][transit] = self.char
            if self.check_to_king(trial, Coord(rank, transit), self.color):
                continue

            trial[rank][transit] = rook
            trial[rank][rook_file] = "-"
            trial[rank][destination] = self.char
            if not self.check_to_king(trial, Coord(rank, destination), self.color):
                self.possible_moves.append(
                    CoordCastling(rank, destination, flag if white else flag.lower()),
                )

    @staticmethod
    def check_to_king(board: list[list], coord_of_king: Coord, color: Color) -> bool:
        """Return whether moving to a square would leave the king in check."""
        my_case = color is Color.white

        # ROOK
        for changed_y in range(coord_of_king.y + 1, BOARD_SIZE):
            cell = board[changed_y][coord_of_king.x]
            if cell != "-":
                if cell.isupper() == my_case:
                    break
                if cell.upper() == "R" or cell.upper() == "Q":
                    return True
                break

        for changed_y in range(coord_of_king.y - 1, -1, -1):
            cell = board[changed_y][coord_of_king.x]
            if cell != "-":
                if cell.isupper() == my_case:
                    break
                if cell.upper() == "R" or cell.upper() == "Q":
                    return True
                break

        for changed_x in range(coord_of_king.x + 1, BOARD_SIZE):
            cell = board[coord_of_king.y][changed_x]
            if cell != "-":
                if cell.isupper() == my_case:
                    break
                if cell.upper() == "R" or cell.upper() == "Q":
                    return True
                break

        for changed_x in range(coord_of_king.x - 1, -1, -1):
            cell = board[coord_of_king.y][changed_x]
            if cell != "-":
                if cell.isupper() == my_case:
                    break
                if cell.upper() == "R" or cell.upper() == "Q":
                    return True
                break

        # BISHOP
        start_y = coord_of_king.y + 1
        start_x = coord_of_king.x + 1
        while start_y < BOARD_SIZE and start_x < BOARD_SIZE:
            cell = board[start_y][start_x]
            if cell != "-":
                if cell.isupper() == my_case:
                    break
                if cell.upper() == "B" or cell.upper() == "Q":
                    return True
                break
            start_y += 1
            start_x += 1

        start_y = coord_of_king.y + 1
        start_x = coord_of_king.x - 1
        while start_y < BOARD_SIZE and start_x >= 0:
            cell = board[start_y][start_x]
            if cell != "-":
                if cell.isupper() == my_case:
                    break
                if cell.upper() == "B" or cell.upper() == "Q":
                    return True
                break
            start_y += 1
            start_x -= 1

        start_y = coord_of_king.y - 1
        start_x = coord_of_king.x + 1
        while start_y >= 0 and start_x < BOARD_SIZE:
            cell = board[start_y][start_x]
            if cell != "-":
                if cell.isupper() == my_case:
                    break
                if cell.upper() == "B" or cell.upper() == "Q":
                    return True
                break
            start_y -= 1
            start_x += 1

        start_y = coord_of_king.y - 1
        start_x = coord_of_king.x - 1
        while start_y >= 0 and start_x >= 0:
            cell = board[start_y][start_x]
            if cell != "-":
                if cell.isupper() == my_case:
                    break
                if cell.upper() == "B" or cell.upper() == "Q":
                    return True
                break
            start_y -= 1
            start_x -= 1

        # KNIGHT Part
        knight_y, knight_x = coord_of_king.y + 2, coord_of_king.x + 1
        if knight_y < BOARD_SIZE and knight_x < BOARD_SIZE:
            cell = board[knight_y][knight_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "N"
            ):
                return True

        knight_y, knight_x = coord_of_king.y + 1, coord_of_king.x + 2
        if knight_y < BOARD_SIZE and knight_x < BOARD_SIZE:
            cell = board[knight_y][knight_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "N"
            ):
                return True

        knight_y, knight_x = coord_of_king.y + 1, coord_of_king.x - 2
        if knight_y < BOARD_SIZE and knight_x >= 0:
            cell = board[knight_y][knight_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "N"
            ):
                return True

        knight_y, knight_x = coord_of_king.y - 1, coord_of_king.x + 2
        if knight_y >= 0 and knight_x < BOARD_SIZE:
            cell = board[knight_y][knight_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "N"
            ):
                return True

        knight_y, knight_x = coord_of_king.y - 1, coord_of_king.x - 2
        if knight_y >= 0 and knight_x >= 0:
            cell = board[knight_y][knight_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "N"
            ):
                return True

        knight_y, knight_x = coord_of_king.y + 2, coord_of_king.x - 1
        if knight_y < BOARD_SIZE and knight_x >= 0:
            cell = board[knight_y][knight_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "N"
            ):
                return True

        knight_y, knight_x = coord_of_king.y - 2, coord_of_king.x + 1
        if knight_y >= 0 and knight_x < BOARD_SIZE:
            cell = board[knight_y][knight_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "N"
            ):
                return True

        knight_y, knight_x = coord_of_king.y - 2, coord_of_king.x - 1
        if knight_y >= 0 and knight_x >= 0:
            cell = board[knight_y][knight_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "N"
            ):
                return True

        # PAWN part
        if my_case:
            pawn_y = coord_of_king.y - 1
            pawn_x = coord_of_king.x - 1
            if (
                pawn_y >= 0
                and pawn_x >= 0
                and board[pawn_y][pawn_x] == "p"
            ):
                return True
            pawn_x = coord_of_king.x + 1
            if (
                pawn_y >= 0
                and pawn_x < BOARD_SIZE
                and board[pawn_y][pawn_x] == "p"
            ):
                return True
        else:
            pawn_y = coord_of_king.y + 1
            pawn_x = coord_of_king.x - 1
            if (
                pawn_y < BOARD_SIZE
                and pawn_x >= 0
                and board[pawn_y][pawn_x] == "P"
            ):
                return True
            pawn_x = coord_of_king.x + 1
            if (
                pawn_y < BOARD_SIZE
                and pawn_x < BOARD_SIZE
                and board[pawn_y][pawn_x] == "P"
            ):
                return True

        # KING PART
        king_y, king_x = coord_of_king.y + 1, coord_of_king.x + 1
        if king_y < BOARD_SIZE and king_x < BOARD_SIZE:
            cell = board[king_y][king_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "K"
            ):
                return True

        king_y, king_x = coord_of_king.y + 1, coord_of_king.x - 1
        if king_y < BOARD_SIZE and king_x >= 0:
            cell = board[king_y][king_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "K"
            ):
                return True

        king_y, king_x = coord_of_king.y + 1, coord_of_king.x
        if king_y < BOARD_SIZE and king_x >= 0:
            cell = board[king_y][king_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "K"
            ):
                return True

        king_y, king_x = coord_of_king.y - 1, coord_of_king.x + 1
        if king_y >= 0 and king_x < BOARD_SIZE:
            cell = board[king_y][king_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "K"
            ):
                return True

        king_y, king_x = coord_of_king.y - 1, coord_of_king.x - 1
        if king_y >= 0 and king_x >= 0:
            cell = board[king_y][king_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "K"
            ):
                return True

        king_y, king_x = coord_of_king.y - 1, coord_of_king.x
        if king_y >= 0:
            cell = board[king_y][king_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "K"
            ):
                return True

        king_y, king_x = coord_of_king.y, coord_of_king.x + 1
        if king_y >= 0 and king_x < BOARD_SIZE:
            cell = board[king_y][king_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "K"
            ):
                return True

        king_y, king_x = coord_of_king.y, coord_of_king.x - 1
        if king_y >= 0 and king_x >= 0:
            cell = board[king_y][king_x]
            if (
                cell.isupper() != board[coord_of_king.y][coord_of_king.x].isupper()
                and cell.upper() == "K"
            ):
                return True

        return False

    def __repr__(self) -> str:
        """Return the FEN symbol for this figure."""
        return str(self.type_of_figure.value)
