from sys import stdin

input_moves: list = list(stdin.readline())
distance: int = 0
where_i_am: str = "r"

distances: dict = {
    "r": {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6},
    "o": {"o": 6, "y": 1, "g": 2, "b": 3, "v": 4, "r": 5},
    "y": {"o": 5, "y": 6, "g": 1, "b": 2, "v": 3, "r": 4},
    "g": {"o": 4, "y": 5, "g": 6, "b": 1, "v": 2, "r": 3},
    "b": {"o": 3, "y": 4, "g": 5, "b": 6, "v": 1, "r": 2},
    "v": {"o": 2, "y": 3, "g": 4, "b": 5, "v": 6, "r": 1},
}

position: int = 0
for character in "rvbgyo":
    count = input_moves.count(character)
    input_moves = [c for c in input_moves if c != character]
    for _ in range(0, count):
        input_moves.insert(position, character)
    position += count

for character in input_moves:
    calculated = distances[where_i_am][character]
    distance += calculated
    where_i_am = character

print(distance)
