import time
import os

maze = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]

N = len(maze)
solution = [[0]*N for _ in range(N)]


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def print_solution():
    for row in solution:
        print(" ".join(str(x) for x in row))
    print()


def solve(x=0, y=0):
    # jika tujuan tercapai
    if x == N-1 and y == N-1:
        solution[x][y] = 1
        clear()
        print("Tujuan tercapai 🎉")
        print_solution()
        return True

    # cek apakah posisi valid
    if 0 <= x < N and 0 <= y < N and maze[x][y] == 1:
        solution[x][y] = 1

        clear()
        print(f"Langkah ke ({x},{y})")
        print_solution()
        time.sleep(0.5)

        # coba ke kanan
        if solve(x, y+1):
            return True

        # coba ke bawah
        if solve(x+1, y):
            return True

        # BACKTRACKING (mundur)
        solution[x][y] = 0
        clear()
        print(f"Mundur dari ({x},{y}) 🔙")
        print_solution()
        time.sleep(0.5)

    return False


print("Maze:")
for row in maze:
    print(row)
print()

if solve():
    print("Solusi ditemukan ✅")
else:
    print("Tidak ada solusi ❌")