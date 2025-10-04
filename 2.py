import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"


def result(field, n):
    for i in range(n):
        for j in range(n):
            if field[i][j] == "#":
                continue  # Skip mines as they don't need a count
            else:
                counter = 0
                # Check the 8 neighboring cells
                if i - 1 >= 0 and field[i - 1][j] == "#":
                    counter += 1
                if j - 1 >= 0 and field[i][j - 1] == "#":
                    counter += 1
                if i + 1 < n and field[i + 1][j] == "#":
                    counter += 1
                if j + 1 < n and field[i][j + 1] == "#":
                    counter += 1
                if i + 1 < n and j - 1 >= 0 and field[i + 1][j - 1] == "#":
                    counter += 1
                if i + 1 < n and j + 1 < n and field[i + 1][j + 1] == "#":
                    counter += 1
                if i - 1 >= 0 and j - 1 >= 0 and field[i - 1][j - 1] == "#":
                    counter += 1
                if i - 1 >= 0 and j + 1 < n and field[i - 1][j + 1] == "#":
                    counter += 1
                field[i][j] = str(counter)  # Replace with the number of mines
    return field  # Return the modified grid


if __name__ == "__main__":
    N = int(input())  # Read the size of the grid
    matrix = []
    for i in range(N):
        parts = input().split()  # Read each row and split by space
        matrix.append(parts)

    # Call the function to process the matrix
    minesweeper = result(matrix, N)

    # Print the result with desired formatting
    for row in minesweeper:
        print("   ".join(row))
