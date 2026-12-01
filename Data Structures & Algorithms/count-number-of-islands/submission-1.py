class Solution:

    def has_n(self, grid, i, j, n, k):
        #l, r, u, d
        out = [0] * 4
        if j != 0:
            out[0] = int(grid[i][j - 1]) % 2
        if j + 1 < k:
            out[1] = int(grid[i][j + 1]) % 2
        if i != 0:
            out[2] = int(grid[i - 1][j]) % 2
        if i + 1 < n:
            out[3] = int(grid[i + 1][j]) % 2
        
        return out
    
    def go_n(self, grid, i, j, n, k):
        #z = 0
        if grid[i][j] == '0' or grid[i][j] == '2':
            return 0
        if grid[i][j] == '1':
            grid[i][j] = '2'
            out = self.has_n(grid, i, j, n, k)
            if out[0] != 0:
                self.go_n(grid, i, j - out[0], n, k)
            if out[1] != 0:
                self.go_n(grid, i, j + out[1], n, k)
            if out[2] != 0:
                self.go_n(grid, i - out[2], j, n, k)
            if out[3] != 0:
                self.go_n(grid, i + out[3], j, n, k)
            #z += 1
        return 1

    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        k = len(grid[0])
        out2 = 0
        for i in range(n):
            for j in range(k): 
                if grid[i][j] == '1':
                    out2 += 1
                    self.go_n(grid, i, j, n, k)
                    print(i, j)
                ''' if self.go_n(grid, i, j, n, k) != 0:
                    out +=  1 % self.go_n(grid, i, j, n, k) '''
                #print(out, i ,j)
        #print(self.has_n(grid, 0, 0, n, k))
       # print(self.go_n(grid, 0, 0))
        print(out2)
        for i in range(n):
            for j in range(k): 
                print(grid[i][j], end = ' ')
            print()
        return out2
        #for i in range(n):
            #for j in range(k):
                
