def count_islands(grid):
    if not grid:
        return 0

    n, m = len(grid), len(grid[0])
    visited = [[False] * m for _ in range(n)]

    # All 8 directions (up, down, left, right, diagonals)
    directions = [
        (-1, 0),  # up
        (1, 0),   # down
        (0, -1),  # left
        (0, 1),   # right
        (-1, -1), # top-left
        (-1, 1),  # top-right
        (1, -1),  # bottom-left
        (1, 1)    # bottom-right
    ]

    def dfs(x, y):
        visited[x][y] = True
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m:
                if not visited[nx][ny] and grid[nx][ny] == 'L':
                    dfs(nx, ny)

    count = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'L' and not visited[i][j]:
                dfs(i, j)
                count += 1

    return count


# Example usage
if __name__ == "__main__":
    grid = [
        ['L', 'W', 'W', 'L'],
        ['L', 'L', 'W', 'W'],
        ['W', 'W', 'L', 'W'],
        ['W', 'W', 'L', 'L']
    ]
    
    print("Number of islands:", count_islands(grid))
