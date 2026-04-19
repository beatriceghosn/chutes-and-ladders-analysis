import numpy as np
import matplotlib.pyplot as plt
from chutes_and_ladders_markov import *

def transition_matrix(ladders, chutes, sides):
      P = np.zeros((FINISH + 1, FINISH + 1))
      P[FINISH, FINISH] = 1

      for pos in range(FINISH):
            for roll in range(1, sides + 1):
                  nxt = move(pos, roll, ladders, chutes)
                  P[pos, nxt] += 1 / sides

      return P

def get_visit_counts(ladders, chutes, sides):
      P = transition_matrix(ladders, chutes, sides)
      Q = P[:FINISH, :FINISH]
      N = np.linalg.inv(np.eye(FINISH) - Q)
      return N[START]

def square_to_coord(k):
      row = (k - 1) // 10
      col = (k - 1) % 10

      if row % 2 == 1:
            col = 9 - col

      return col, row

def draw_arrows(ax, ladders, chutes):
      for start, end in ladders.items():
            x1, y1 = square_to_coord(start)
            x2, y2 = square_to_coord(end)

            ax.annotate(
                  "",
                  xy=(x2, y2),
                  xytext=(x1, y1),
                  arrowprops=dict(color='green', lw=2, alpha=0.7, arrowstyle="->")
            )

      for start, end in chutes.items():
            x1, y1 = square_to_coord(start)
            x2, y2 = square_to_coord(end)

            ax.annotate(
                  "",
                  xy=(x2, y2),
                  xytext=(x1, y1),
                  arrowprops=dict(color='red', lw=2, alpha=0.7, arrowstyle="->")
            )


def plot_heatmap(visits):
      grid = np.zeros((10, 10))

      for k in range(1, 101):
            row = (k - 1) // 10
            col = (k - 1) % 10

            if row % 2 == 1:
                  col = 9 - col

            if k < 100:
                  grid[row, col] = visits[k]
            else:
                  grid[row, col] = np.nan 

      cmap = plt.cm.Blues.copy()
      cmap.set_bad(color='#ff6b6b')

      fig, ax = plt.subplots(figsize=(6, 6))
      im = ax.imshow(grid, cmap=cmap)

      plt.colorbar(im, ax=ax, label="Expected Visits")
      ax.set_title("Chutes & Ladders Visit Heatmap")

      for i in range(10):
            for j in range(10):
                  square = i * 10 + (j if i % 2 == 0 else 9 - j) + 1
                  ax.text(j, i, str(square),
                        ha='center', va='center',
                        color='black', fontsize=8)

      draw_arrows(ax, ladders, chutes)

      ax.invert_yaxis()
      plt.tight_layout()
      plt.show()


if __name__ == "__main__":
      sides = 6

      visits = get_visit_counts(ladders, chutes, sides)
      plot_heatmap(visits)