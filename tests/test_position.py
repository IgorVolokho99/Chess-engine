import pytest

from src.chess_core.coord import Coord, CoordCastling, CoordEnPassant
from src.chess_core.enums import Color
from src.chess_core.position import Position


@pytest.mark.parametrize(
    ("turn", "flag", "rank", "king_file", "expected_rank", "rights"),
    [
        ("w", "Q", 7, 2, "--KR---R", "kq"),
        ("w", "K", 7, 6, "R----RK-", "kq"),
        ("b", "q", 0, 2, "--kr---r", "KQ"),
        ("b", "k", 0, 6, "r----rk-", "KQ"),
    ],
)
def test_apply_castling(turn, flag, rank, king_file, expected_rank, rights):
    pos = Position(f"r3k2r/8/8/8/8/8/8/R3K2R {turn} KQkq - 0 1")
    king = next(
        figure
        for figure in (pos.white_figures if turn == "w" else pos.black_figures)
        if figure.char.lower() == "k"
    )
    move = next(
        move
        for move in king.possible_moves
        if isinstance(move, CoordCastling) and move.type_of_castling == flag
    )
    assert move == Coord(rank, king_file)

    child = pos.after_move(king.coord, move)
    assert "".join(child.board[rank]) == expected_rank
    assert child.generate_fen_from_board().split()[1:] == (
        ["b", rights, "-", "1", "1"] if turn == "w" else ["w", rights, "-", "1", "2"]
    )
    assert pos.board[rank][4] == king.char

    pos.make_move(king, king.coord, move)
    assert pos.generate_fen_from_board() == child.generate_fen_from_board()


@pytest.mark.parametrize(
    ("fen", "expected"),
    [
        ("4k3/8/8/8/8/8/4p3/R3K2R w KQ - 0 1", set()),
        ("1r2k3/8/8/8/8/8/8/R3K3 w Q - 0 1", {"Q"}),
        ("4k3/8/8/8/8/8/8/4K2R w KQ - 0 1", {"K"}),
        ("4r1k1/8/8/8/8/8/8/R3K2R w KQ - 0 1", set()),
        ("2r1k3/8/8/8/8/8/8/R3K2R w KQ - 0 1", {"K"}),
        ("4k3/8/8/8/8/8/8/R2BK2R w KQ - 0 1", {"K"}),
    ],
)
def test_castling_legality(fen, expected):
    pos = Position(fen)
    king = next(figure for figure in pos.white_figures if figure.char == "K")
    assert {
        move.type_of_castling
        for move in king.possible_moves
        if isinstance(move, CoordCastling)
    } == expected


def test_rook_move_and_capture_remove_castling_rights():
    pos = Position("r3k2r/8/8/8/8/8/8/R3K2R w KQkq - 0 1")
    child = pos.after_move(Coord(7, 0), Coord(0, 0))
    assert child.generate_fen_from_board().split()[2] == "Kk"


@pytest.mark.parametrize(
    ("fen", "start_rank", "end_rank", "target_rank", "target", "pawn"),
    [
        ("4k3/8/8/8/3p4/8/4P3/4K3 w - - 0 1", 6, 4, 5, "e3", "p"),
        ("4k3/4p3/8/3P4/8/8/8/4K3 b - - 0 1", 1, 3, 2, "e6", "P"),
    ],
)
def test_en_passant_after_pawn_double_step(fen, start_rank, end_rank, target_rank, target, pawn):
    pos = Position(fen)
    movers = pos.white_figures if pawn == "p" else pos.black_figures
    pushed = next(figure for figure in movers if figure.char == pawn.swapcase())
    double_step = next(move for move in pushed.possible_moves if move == Coord(end_rank, 4))

    reply = pos.after_move(Coord(start_rank, 4), double_step)
    assert reply.generate_fen_from_board().split()[3] == target
    figures = reply.black_figures if pawn == "p" else reply.white_figures
    capturer = next(figure for figure in figures if figure.char == pawn)
    capture = next(move for move in capturer.possible_moves if isinstance(move, CoordEnPassant))
    assert capture == Coord(target_rank, 4)

    king = next(figure for figure in figures if figure.char.lower() == "k")
    skipped = reply.after_move(king.coord, king.possible_moves[0])
    assert skipped.fen_state.en_passant_cell is None

    result = reply.after_move(capturer.coord, capture)
    assert reply.board[end_rank][4] == pawn.swapcase()
    assert result.board[target_rank][4] == pawn
    assert result.board[end_rank][3:5] == ["-", "-"]
    assert result.fen_state.en_passant_cell is None
    assert result.fen_state.moves_without_pawn == 0
    reply.make_move(capturer, capturer.coord, capture)
    assert reply.generate_fen_from_board() == result.generate_fen_from_board()


@pytest.mark.parametrize("fen", [
    "4k3/8/8/r4pPK/8/8/8/8 w - f6 0 1",  # Removing both pawns exposes the king.
    "4k3/8/8/6PK/8/8/8/8 w - f6 0 1",  # No opposing pawn on f5.
])
def test_en_passant_rejected(fen):
    pos = Position(fen)
    pawn = next(figure for figure in pos.white_figures if figure.char == "P")
    assert not any(isinstance(move, CoordEnPassant) for move in pawn.possible_moves)


class TestPosition:
    @pytest.mark.parametrize(
        "fen", ["rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"]
    )
    def test_generate_board_from_starting_position(self, fen: str) -> None:
        pos = Position(fen)
        assert pos._board[0] == list("rnbqkbnr")
        assert pos._board[1] == list("pppppppp")
        assert pos._board[2] == list("-" * 8)
        assert pos._board[6] == list("PPPPPPPP")
        assert pos._board[7] == list("RNBQKBNR")

        assert (
            pos._fen_state.board_part == "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
        )

    @pytest.mark.parametrize(
        "fen, expected, comment",
        [
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
                [True, True, True, True],
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w Qkq - 0 1",
                [False, True, True, True],
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w Kkq - 0 1",
                [True, False, True, True],
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQq - 0 1",
                [True, True, False, True],
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQk - 0 1",
                [True, True, True, False],
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w Kk - 0 1",
                [True, False, True, False],
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w Qq - 0 1",
                [False, True, False, True],
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w - - 0 1",
                [False, False, False, False],
                "Test_1",
            ),
        ],
    )
    def test_castling(self, fen: str, expected: list, comment: str) -> None:
        pos = Position(fen)

        assert pos._fen_state.white_short_castling == expected[0], comment + " 1 assert"
        assert pos._fen_state.white_long_castling == expected[1], comment + " 2 assert"
        assert pos._fen_state.black_short_castling == expected[2], comment + " 3 assert"
        assert pos._fen_state.black_long_castling == expected[3], comment + " 4 assert"

    @pytest.mark.parametrize(
        "fen, expected_color, comment",
        [
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
                Color.white,
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR b KQkq - 0 1",
                Color.black,
                "Test_2",
            ),
        ],
    )
    def test_color(self, fen: str, expected_color: Color, comment) -> None:
        pos = Position(fen)
        assert pos._fen_state.active_color == expected_color, comment

    @pytest.mark.parametrize(
        "fen, expected_coord, comment",
        [
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
                None,
                "Test_1",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq e3 0 1",
                Coord(5, 4),
                "Test_2",
            ),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq b5 0 1",
                Coord(3, 1),
                "Test_3",
            ),
        ],
    )
    def test_el_passant_cell(
        self, fen: str, expected_coord: Coord, comment: str
    ) -> None:
        pos = Position(fen)
        assert pos._fen_state.en_passant_cell == expected_coord, comment

    @pytest.mark.parametrize(
        "fen, expected_count, comment",
        [
            ("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1", 0, "Test_1"),
            ("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 5 1", 5, "Test_2"),
            ("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 17 1", 17, "Test_3"),
        ],
    )
    def test_move_without_pawn(
        self, fen: str, expected_count: int, comment: str
    ) -> None:
        pos = Position(fen)
        assert pos._fen_state.moves_without_pawn == expected_count, comment

    @pytest.mark.parametrize(
        "fen, expected_count, comment",
        [
            ("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1", 1, "Test_1"),
            ("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 5 17", 17, "Test_2"),
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 17 112",
                112,
                "Test_3",
            ),
        ],
    )
    def test_move_clock(self, fen: str, expected_count: int, comment: str) -> None:
        pos = Position(fen)
        assert pos._fen_state.move_clock == expected_count, comment

    @pytest.mark.parametrize(
        "fen, expected_white_coord, expected_black_coord, comment",
        [
            (
                "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
                Coord(7, 4),
                Coord(0, 4),
                "Test_1",
            ),
            ("8/8/4k3/8/8/2K5/8/8 w - - 0 1", Coord(5, 2), Coord(2, 4), "Test_1"),
        ],
    )
    def test_coordinates_of_kings(
        self,
        fen: str,
        expected_white_coord: Coord,
        expected_black_coord: Coord,
        comment: str,
    ) -> None:
        pos = Position(fen)
        assert pos._coord_of_white_king == expected_white_coord, comment + " 1 assert"
        assert pos._coord_of_black_king == expected_black_coord, comment + " 2 assert"
