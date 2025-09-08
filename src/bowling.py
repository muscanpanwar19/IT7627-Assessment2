class BowlingGame:
    def __init__(self):
        self.rolls = []
 
    def roll(self, pins: int):
        if not isinstance(pins, int):
            raise ValueError("Pins must be an integer")
        if pins < 0 or pins > 10:
            raise ValueError("Pins must be between 0 and 10")
 
        if self.is_game_complete():
            raise ValueError("Game already complete")
 
        self.rolls.append(pins)
 
        # validate frames as rolls are added
        self._validate_current_state()
 
    def score(self) -> int:
        score = 0
        i = 0
        for frame in range(10):
            if self.rolls[i] == 10:  # strike
                score += 10 + self.rolls[i + 1] + self.rolls[i + 2]
                i += 1
            elif self.rolls[i] + self.rolls[i + 1] == 10:  # spare
                score += 10 + self.rolls[i + 2]
                i += 2
            else:  # open frame
                score += self.rolls[i] + self.rolls[i + 1]
                i += 2
        return score
 
    # --- helpers ---
 
    def is_game_complete(self) -> bool:
        """Detect if 10 frames are already complete."""
        i = 0
        for frame in range(10):
            if i >= len(self.rolls):
                return False
            if self.rolls[i] == 10:  # strike
                i += 1
            else:
                if i + 1 >= len(self.rolls):
                    return False
                i += 2
            if frame == 9:  # 10th frame
                if self.rolls[i - 1] == 10:  # strike in 10th
                    return len(self.rolls) >= i + 2
                elif self.rolls[i - 2] + self.rolls[i - 1] == 10:  # spare in 10th
                    return len(self.rolls) >= i + 1
                else:  # open frame
                    return True
        return True
 
    def _validate_current_state(self):
        """Validate illegal situations like 7+5 in a frame, or too many rolls in 10th."""
        i = 0
        for frame in range(1, 11):
            if i >= len(self.rolls):
                return
 
            if frame < 10:
                if self.rolls[i] == 10:
                    i += 1
                else:
                    if i + 1 < len(self.rolls):
                        if self.rolls[i] + self.rolls[i + 1] > 10:
                            raise ValueError("Frame total cannot exceed 10")
                        i += 2
                    else:
                        return
            else:  # 10th frame
                r1 = self.rolls[i] if i < len(self.rolls) else None
                r2 = self.rolls[i + 1] if i + 1 < len(self.rolls) else None
                r3 = self.rolls[i + 2] if i + 2 < len(self.rolls) else None
 
                if r1 is None:
                    return
                if r2 is not None and r1 != 10 and r1 + r2 > 10:
                    raise ValueError("Tenth frame first two rolls cannot exceed 10")
 
                allow_third = (r1 == 10) or (r2 is not None and r1 + r2 == 10)
                if r3 is not None and not allow_third:
                    raise ValueError("No third roll allowed in 10th frame")
                return
            """

Bowling scoring engine module.
 
Implements the BowlingGame class which can record rolls and calculate scores

according to ten-pin bowling rules.

"""
 
class BowlingGame:

    """A ten-pin bowling game scorer."""
 
    def __init__(self):

        """Initialize a new bowling game with an empty roll list."""

        self.rolls = []
 
    def roll(self, pins: int):

        """

        Record a roll.
 
        Args:

            pins (int): The number of pins knocked down.

        Raises:

            ValueError: If pins is not an int or outside 0–10.

        """

        if not isinstance(pins, int):

            raise ValueError("Pins must be an integer")

        if pins < 0 or pins > 10:

            raise ValueError("Pins must be between 0 and 10")

        self.rolls.append(pins)
 
    def score(self) -> int:

        """

        Calculate the current score of the game.
 
        Returns:

            int: The total score for all frames played so far.

        """

        score = 0

        i = 0

        for frame in range(10):

            if self.rolls[i] == 10:

                score += 10 + self.rolls[i + 1] + self.rolls[i + 2]

                i += 1

            elif self.rolls[i] + self.rolls[i + 1] == 10:

                score += 10 + self.rolls[i + 2]

                i += 2

            else:

                score += self.rolls[i] + self.rolls[i + 1]

                i += 2

        return score

 