"""
Solves 0h h1 boards with logic alone. It only fills in tiles it is sure about,
so it never has to guess or take one back.

In the grid, yellow is 1, blue is 2 and an empty tile is 0.
"""
from itertools import product

def possible_lines(n):
    """
    Every full row or column the rules allow: as many 1s as 2s, and never three
    of the same in a row.
    """
    return [line for line in product([1, 2], repeat=n)
            if line.count(1) == line.count(2)
            and all(len(set(line[i:i + 3])) > 1 for i in range(n - 2))]

def certain_tiles(line, others, allowed):
    """
    The line with every tile filled in that can only be one color.

    Goes through every way to finish the line, leaving out the ones that would
    make it the same as another line. If a tile has the same color in all of
    them, it has to be that color.
    """
    ways = [way for way in allowed
            if way not in others
            and all(tile == 0 or tile == color for tile, color in zip(line, way))]
    return [colors[0] if len(set(colors)) == 1 else 0 for colors in zip(*ways)]

# Grid is the grid, n is the size of the grid
def solve(grid, n):
    """
    Fill in the grid, one row or column at a time, until nothing new turns up.
    Returns True if that fills the whole grid.
    """
    allowed = possible_lines(n)
    rows = [[(row, col) for col in range(n)] for row in range(n)]
    cols = [[(row, col) for row in range(n)] for col in range(n)]

    found = True
    while found:
        found = False
        for lines in (rows, cols):
            for cells in lines:
                line = [grid[row][col] for row, col in cells]
                if 0 not in line:
                    continue
                others = [tuple(grid[row][col] for row, col in other) for other in lines]
                for (row, col), color in zip(cells, certain_tiles(line, others, allowed)):
                    if grid[row][col] != color:
                        grid[row][col] = color
                        found = True
    return all(0 not in row for row in grid)

def print_grid(grid):
    for row in grid:
        print(' '.join(str(row)))

def main(grid, n):
    # Initialize the grid with 0 to indicate empty cells.
    if solve(grid, n):
        # print_grid(grid)
        return(grid)
    else:
        print("Logic alone can't finish this board.")

if __name__ == "__main__":
    size = 6  # Size of the grid, change this to the desired even number between 4 and 12
    problematic_grid = ([ 1 ,   0 ,   0 ,   0 ,   0 ,   0 ],
[ 1 ,   0 ,   0 ,   0 ,   2 ,   0 ],
[ 0 ,   2 ,   0 ,   0 ,   2 ,   0 ],
[ 0 ,   0 ,   0 ,   1 ,   0 ,   0 ],
[ 0 ,   0 ,   0 ,   0 ,   0 ,   0 ],
[ 0 ,   0 ,   2 ,   0 ,   0 ,   0 ])
    print_grid(main(problematic_grid, size))
