from typing import List

class Game:
    """Represents a single player's bowling game."""

    def __init__(self):
        self.rolls: List[int] = []

    def roll(self, pins: int) -> None:
        """Record a roll."""
        if not isinstance(pins, int):
            raise ValueError("pins must be integer")
        if pins < 0 or pins > 10:
            raise ValueError("pins must be between 0 and 10")

        # Basic validation
        self.rolls.append(pins)

        if len(self.rolls) > 21:  # max rolls in a game
            raise ValueError("too many rolls recorded; game should be finished")

    def score(self) -> int:
        """Compute and return the total score for the game."""
        rolls = self.rolls
        total = 0
        roll_index = 0

        for frame in range(10):
            if roll_index >= len(rolls):
                raise ValueError("Incomplete game: not enough rolls to compute 10 frames")

            # Strike
            if rolls[roll_index] == 10:
                if roll_index + 2 >= len(rolls):
                    raise ValueError("Incomplete game: strike frame missing bonus rolls")
                total += 10 + rolls[roll_index + 1] + rolls[roll_index + 2]
                roll_index += 1
            else:
                if roll_index + 1 >= len(rolls):
                    raise ValueError("Incomplete game: frame missing second roll")
                frame_pins = rolls[roll_index] + rolls[roll_index + 1]
                if frame_pins > 10:
                    raise ValueError(f"Invalid frame: pins in a frame cannot exceed 10 (frame {frame+1})")

                if frame_pins == 10:  # Spare
                    if roll_index + 2 >= len(rolls):
                        raise ValueError("Incomplete game: spare frame missing bonus roll")
                    total += 10 + rolls[roll_index + 2]
                else:
                    total += frame_pins
                roll_index += 2

        return total
