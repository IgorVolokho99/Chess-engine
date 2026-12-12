"""Модуль, который содержит реализацию шахматной позиции."""

from copy import copy

from src.chess_core.coord import Coord, CoordCastling, CoordEnPassant
from src.chess_core.enums import Color
from src.chess_core.fen_state import FenState
from src.chess_core.figure import Figure

QUEENSIDE_KING_FILE = 2
PAWN_DOUBLE_STEP = 2


class Position:
    """Реализация шахматной позиции."""

    def __init__(self, fen: str) -> None:
        """Иницилизирует позицию принимая на вход fen-параметр.

        Args:
            fen: Строка, представляющая из себя нотацию Форсайта — Эдвардса.

        """
        self._fen = fen
        self._board = [["-"] * 8 for _ in range(8)]
        self._white_figures = []
        self._black_figures = []
        self._white_coords = []
        self._black_coords = []
        self._coord_of_white_king = None
        self._coord_of_black_king = None
        self._fen_state = None
        self._initialize()

    def _initialize(self) -> None:
        self._fen_state = FenState(self._fen)
        self.fill_board()
        self.fill_figures_and_coords()
        self.generate_moves()

    @property
    def board(self) -> list[list[str]]:
        """Return the mutable board representation."""
        return self._board

    @property
    def fen_state(self) -> FenState:
        """Return the parsed state of the current FEN position."""
        return self._fen_state

    @property
    def white_figures(self) -> list[Figure]:
        """Return the white figures in this position."""
        return self._white_figures

    @property
    def black_figures(self) -> list[Figure]:
        """Return the black figures in this position."""
        return self._black_figures

    def fill_board(self) -> None:
        """Populate the board from the piece-placement part of the FEN."""
        board_parts = self._fen_state.board_part.split("/")
        for i, part in enumerate(board_parts):
            j = 0
            for cell in part:
                if cell.isdigit():
                    j += int(cell)
                else:
                    self._board[i][j] = cell
                    j += 1

    def fill_figures_and_coords(self) -> None:
        """Create figure objects and cache the king coordinates."""
        board_parts = self._fen_state.board_part.split("/")
        for i, part in enumerate(board_parts):
            j = 0
            for cell in part:
                if cell.isdigit():
                    j += int(cell)
                else:
                    if cell == "K":
                        self._coord_of_white_king = Coord(i, j)
                    elif cell == "k":
                        self._coord_of_black_king = Coord(i, j)
                    self._add_figure(cell, i, j)
                    self._board[i][j] = cell
                    j += 1

    def _add_figure(self, char: str, y: int, x: int) -> None:
        coord = Coord(y, x)
        figure = Figure(char, coord)
        if char.isupper():
            self._white_figures.append(figure)
            self._white_coords.append(coord)
        else:
            self._black_figures.append(figure)
            self._black_coords.append(coord)

    def generate_fen_from_board(self) -> str:
        """Build a FEN string from the current board and state."""
        fen = ""
        for line in self._board:
            s = ""
            counter = 0
            for cell in line:
                if cell == "-":
                    counter += 1
                else:
                    if counter != 0:
                        s += str(counter)
                    s += cell
                    counter = 0
            if counter:
                s += str(counter)
            if counter != 0:
                s += str(counter)

            fen += s + "/"
        fen = fen[:-1]

        if self._fen_state.active_color is Color.white:
            fen += " w "
        else:
            fen += " b "

        if self._fen_state.white_short_castling:
            fen += "K"
        if self._fen_state.white_long_castling:
            fen += "Q"
        if self._fen_state.black_short_castling:
            fen += "k"
        if self._fen_state.black_long_castling:
            fen += "q"

        fen = fen + "-" if fen.endswith(" ") else fen
        fen += " "

        if self._fen_state.en_passant_cell is not None:
            en_passant = self._fen_state.en_passant_cell.chess_string_visualization()
            fen += en_passant.lower() + " "
        else:
            fen += "- "

        fen += str(self._fen_state.moves_without_pawn) + " "
        fen += str(self._fen_state.move_clock)

        return fen

    def generate_moves(self) -> None:
        """Generate legal moves for every figure in the active position."""
        active_figures = (
            self._white_figures
            if self._fen_state.active_color == Color.white
            else self._black_figures
        )
        coord_of_king = (
            self._coord_of_white_king
            if self._fen_state.active_color == Color.white
            else self._coord_of_black_king
        )
        for figure in active_figures:
            figure.generate_move(self._board, coord_of_king, self._fen_state)

    def show_board(self) -> None:
        """Perform this operation."""
        for line in self._board:
            for _cell in line:
                pass

    def show_moves(self) -> None:
        """Perform this operation."""
        figures = (
            self._white_figures
            if self._fen_state.active_color is Color.white
            else self._black_figures
        )

        for y, line in enumerate(self._board):
            for x, cell in enumerate(line):
                if cell == "-":
                    maybe_attack = Coord(y, x)
                    counter = 0
                    for figure in figures:
                        if maybe_attack in figure.possible_moves:
                            counter += 1
                        if counter != 0:
                            break
                    else:
                        pass
                else:
                    maybe_attack = Coord(y, x)
                    for figure in figures:
                        if maybe_attack in figure.possible_moves:
                            break
                    else:
                        pass

    def make_move(self, figure: Figure, move_from: Coord, move_to: Coord) -> None:
        """Apply a generated move and refresh the position."""
        self._apply_move_to_board(move_from, move_to)
        figure.coord = Coord(move_to.y, move_to.x)
        self._fen = self.generate_fen_from_board()
        self._white_figures.clear()
        self._black_figures.clear()
        self._white_coords.clear()
        self._black_coords.clear()
        self._initialize()

    def after_move(self, move_from: Coord, move_to: Coord) -> Position:
        """Build a search child from a generated move without changing the parent."""
        child = copy(self)
        child._board = [row.copy() for row in self._board]  # noqa: SLF001
        child._fen_state = copy(self._fen_state)  # noqa: SLF001
        child._apply_move_to_board(move_from, move_to)  # noqa: SLF001
        return Position(child.generate_fen_from_board())

    def _apply_move_to_board(self, move_from: Coord, move_to: Coord) -> None:
        """Update board squares and FEN state for a generated move."""
        piece = self._board[move_from.y][move_from.x]
        captured = self._board[move_to.y][move_to.x]
        white = piece.isupper()
        state = self._fen_state

        if isinstance(move_to, CoordCastling):
            rook_from, rook_to = (0, 3) if move_to.x == QUEENSIDE_KING_FILE else (7, 5)
            row = self._board[move_from.y]
            row[rook_to], row[rook_from] = row[rook_from], "-"
        elif isinstance(move_to, CoordEnPassant):
            self._board[move_from.y][move_to.x] = "-"

        if (piece == "K" or (piece == "R" and move_from == Coord(7, 0))) or (
            captured == "R" and move_to == Coord(7, 0)
        ):
            state.white_long_castling = False
        if (piece == "K" or (piece == "R" and move_from == Coord(7, 7))) or (
            captured == "R" and move_to == Coord(7, 7)
        ):
            state.white_short_castling = False
        if (piece == "k" or (piece == "r" and move_from == Coord(0, 0))) or (
            captured == "r" and move_to == Coord(0, 0)
        ):
            state.black_long_castling = False
        if (piece == "k" or (piece == "r" and move_from == Coord(0, 7))) or (
            captured == "r" and move_to == Coord(0, 7)
        ):
            state.black_short_castling = False

        self._board[move_to.y][move_to.x] = piece
        self._board[move_from.y][move_from.x] = "-"
        state.en_passant_cell = None
        if piece.lower() == "p" and abs(move_to.y - move_from.y) == PAWN_DOUBLE_STEP:
            target_rank = (move_from.y + move_to.y) // 2
            state.en_passant_cell = CoordEnPassant(target_rank, move_from.x)
        if piece.lower() == "p" or captured != "-":
            state.moves_without_pawn = 0
        else:
            state.moves_without_pawn += 1
        if not white:
            state.move_clock += 1
        state.active_color = Color.black if white else Color.white

    def is_win(self) -> True:
        """Perform this operation."""
        active_figures = (
            self._white_figures
            if self._fen_state.active_color is Color.white
            else self._black_figures
        )

        return all(not figure.possible_moves for figure in active_figures)


if __name__ == "__main__":
    position = Position("rnbqkbnr/pppppppp/8/8/8/BN3NBQ/PPPPPPPP/R3K2R w KQkq - 0 1")
    position.show_moves()
