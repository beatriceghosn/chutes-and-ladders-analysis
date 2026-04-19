import numpy as np

START = 0
FINISH = 100

ladders = {
      1: 38, 5: 14, 9: 31, 21: 42, 28: 84,
      35: 44, 51: 67, 71: 91, 80: 100
}

chutes = {
      16: 6, 48: 26, 49: 11, 56: 53, 62: 19,
      64: 60, 87: 24, 93: 73, 95: 76, 98: 78
}

def move(pos, roll, ladders, chutes):
      nxt = pos + roll
      if nxt > FINISH:
            return pos
      if nxt in ladders:
            return ladders[nxt]
      if nxt in chutes:
            return chutes[nxt]

      return nxt


def expected_moves(ladders, chutes, sides, tol=1e-10, max_iter=100000):
    E = np.zeros(FINISH + 1)

    for _ in range(max_iter):
        old = E.copy()

        for pos in range(FINISH - 1, -1, -1):
            total = 0
            for roll in range(1, sides + 1):
                nxt = move(pos, roll, ladders, chutes)
                total += old[nxt]
            E[pos] = 1 + total / sides

        if np.max(np.abs(E - old)) < tol:
            return E[START]

    return E[START]


def test_die_sides(ladders, chutes):
      print("\nDie Sides Test")
      for s in [4, 6, 8, 10, 12, 20, 24, 28]:
            val = expected_moves(ladders, chutes, s)
            print(f"{s}-sided die: {val:.2f}")


def test_ladder_influence(ladders, chutes, sides):
      base = expected_moves(ladders, chutes, sides)

      for start in ladders:
            temp = ladders.copy()
            end = temp.pop(start)

            val = expected_moves(temp, chutes, sides)
            print(f"Remove ladder {start}->{end}: {val - base:.2f}")


def test_chute_influence(ladders, chutes, sides):
      base = expected_moves(ladders, chutes, sides)

      for start in chutes:
            temp = chutes.copy()
            end = temp.pop(start)

            val = expected_moves(ladders, temp, sides)
            print(f"Remove chute {start}->{end}: {val - base:.2f}")


def remove_all_ladders_test(ladders, chutes, sides):
      base = expected_moves(ladders, chutes, sides)
      no_ladders = expected_moves({}, chutes, sides)

      print("\nRemove All Ladders Test")
      print(f"Baseline: {base:.2f}")
      print(f"No ladders: {no_ladders:.2f}")
      print(f"Increase: {no_ladders - base:.2f}")


def remove_all_chutes_test(ladders, chutes, sides):
      base = expected_moves(ladders, chutes, sides)
      no_chutes = expected_moves(ladders, {}, sides)

      print("\nRemove All Chutes Test")
      print(f"Baseline: {base:.2f}")
      print(f"No chutes: {no_chutes:.2f}")
      print(f"Decrease: {base - no_chutes:.2f}")

# if __name__ == "__main__":
#       sides = 6

#       print("Baseline:", expected_moves(ladders, chutes, sides))

#       test_die_sides(ladders, chutes)

#       print("\nLadder Influence:")
#       test_ladder_influence(ladders, chutes, sides)

#       print("\nChute Influence:")
#       test_chute_influence(ladders, chutes, sides)

#       remove_all_ladders_test(ladders, chutes, sides)
#       remove_all_chutes_test(ladders, chutes, sides)