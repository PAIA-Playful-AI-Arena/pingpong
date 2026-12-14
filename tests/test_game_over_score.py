import pytest

from mlgame.game.paia_game import GameStatus
from src.game import PingPong


def _commands():
    return {"1P": "NONE", "2P": "NONE"}


def _place_ball_past_1p(game: PingPong):
    """把球放在 1P 球拍下方，下一幀 update 會判 2P 得分。"""
    game._ball_served = True
    game._ball.rect.top = game._platform_1P.rect.bottom + 20
    game._ball._speed = [0, 0]


@pytest.fixture
def game():
    return PingPong(difficulty="NORMAL", game_over_score=3)


def test_point_continues_until_game_over_score(game: PingPong):
    for expected_score in (1, 2):
        _place_ball_past_1p(game)
        assert game.update(_commands()) is None
        assert game._score == [0, expected_score]
        assert game._point_pending_reset is True

        assert game.update(_commands()) is None
        assert game._score == [0, expected_score]
        assert game._ball_served is False
        assert game.get_game_status() == GameStatus.GAME_ALIVE

    _place_ball_past_1p(game)
    assert game.update(_commands()) == "QUIT"
    assert game._score == [0, 3]
    assert game._point_pending_reset is False
