class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        x = []
        
        for row in grid:
            x.append(row.copy())

        queue = deque()
        fresh_oranges = 0    

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:     # rotten 
                    queue.append((r,c))
                elif grid[r][c] == 1:
                    fresh_oranges += 1

        minutes = 0

        while len(queue) != 0 and fresh_oranges >0:
            minutes += 1
            total_rotten = len(queue)

            for _ in range(total_rotten):
                i,j = queue.popleft()
                for r,c in [(-1,0) , (1,0) , (0,-1) , (0,1)]:
                    new_r = i+r
                    new_c = j+c
                    if new_r < 0 or new_r == rows or new_c < 0 or new_c == cols:
                        continue
                    if grid[new_r][new_c] == 0 or grid[new_r][new_c] == 2:
                        continue

                    fresh_oranges -= 1
                    grid[new_r][new_c] = 2
                    queue.append((new_r,new_c))

        if fresh_oranges>0:
            return -1
        return minutes                        
