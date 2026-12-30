import unittest

from guess_game import get_hint, move


class TestGuessGame(unittest.TestCase):
    def test_move_up(self):
        self.assertEqual(move(50, "w"), 60)

    def test_move_down(self):
        self.assertEqual(move(50, "s"), 40)

    def test_unknown_action(self):
        self.assertEqual(move(50, "hello"), 50)

    def test_hint(self):
        self.assertEqual(get_hint(50, 70), "Загадане число більше")
        self.assertEqual(get_hint(50, 20), "Загадане число менше")
        self.assertEqual(get_hint(50, 50), "Вгадано!")


if __name__ == "__main__":
    unittest.main()
