class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if image[sr][sc] == color:
            return image

        x = []
        for row in image:
            x.append(row.copy())

        rows = len(x)
        cols = len(x[0])

        initial_col = x[sr][sc]

        self.dfs(sr,sc,initial_col,rows,cols,x,color)

        return x


    def dfs(self , r , c , initial_col , rows , cols , x , color):
        if r<0 or r==rows or c<0 or c==cols:
            return 
        if x[r][c] != initial_col:
            return 
        if x[r][c] == color:
            return
        x[r][c] = color
        self.dfs(r-1 , c , initial_col , rows , cols , x , color)    #up
        self.dfs(r+1 , c , initial_col , rows , cols , x , color)    #down
        self.dfs(r , c-1 , initial_col , rows , cols , x , color)    #left
        self.dfs(r , c+1 , initial_col , rows , cols , x , color)    #right

        