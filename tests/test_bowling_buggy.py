import pytest
from src.bowling_buggy import BowlingGame

def roll_many(game, times, pins):
    for _ in range(times):
        game.roll(pins)

def test_gutter_game():
    g = BowlingGame()
    roll_many(g, 20, 0)
    assert g.score() == 0

def test_all_ones():
    g = BowlingGame()
    roll_many(g, 20, 1)
    assert g.score() == 20

def test_single_spare_then_three():
    g = BowlingGame()
    g.roll(5); g.roll(5)
    g.roll(3)
    roll_many(g, 17, 0)
    assert g.score() == 16

def test_single_strike_then_three_and_four():
    g = BowlingGame()
    g.roll(10)
    g.roll(3); g.roll(4)
    roll_many(g, 16, 0)
    assert g.score() == 24

def test_double_strike_then_four_and_two():
    g = BowlingGame()
    g.roll(10); g.roll(10); g.roll(4); g.roll(2)
    roll_many(g, 14, 0)
    assert g.score() == 46

def test_perfect_game():
    g = BowlingGame()
    roll_many(g, 12, 10)
    assert g.score() == 300

def test_all_spares():
    g = BowlingGame()
    roll_many(g, 21, 5)
    assert g.score() == 150

def test_tenth_spare_bonus():
    g = BowlingGame()
    roll_many(g, 18, 0)
    g.roll(5); g.roll(5); g.roll(7)
    assert g.score() == 17

def test_tenth_strike_chain():
    g = BowlingGame()
    roll_many(g, 18, 0)
    g.roll(10); g.roll(10); g.roll(10)
    assert g.score() == 30

def test_invalid_frame_overflow_raises():
    g = BowlingGame()
    g.roll(7)
    with pytest.raises(ValueError):
        g.roll(5)

def test_no_rolls_after_game_complete():
    g = BowlingGame()
    roll_many(g, 12, 10)
    with pytest.raises(ValueError):
        g.roll(0)

def test_random_realistic_sequence():
    g = BowlingGame()
    seq = [1,4, 4,5, 6,4, 5,5, 10, 0,1, 7,3, 6,4, 10, 2,8,6]
    for r in seq:
        g.roll(r)
    assert g.score() == 133

def test_tenth_two_open_rolls_only():
    g = BowlingGame()
    roll_many(g, 18, 0)
    g.roll(3); g.roll(5)
    with pytest.raises(ValueError):
        g.roll(1)

def test_tenth_first_two_not_exceed_ten_if_no_strike():
    g = BowlingGame()
    roll_many(g, 18, 0)
    g.roll(8)
    with pytest.raises(ValueError):
        g.roll(5)
