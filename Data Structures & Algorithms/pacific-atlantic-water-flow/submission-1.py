class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        res = []
        atlV, pacV = set(), set()

        # Helper dfs function 
        def dfs(r, c, visited):
            visited.add((r, c))

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc

                if (0 <= nr < ROWS and 
                0 <= nc < COLS and 
                heights[nr][nc] >= heights[r][c] and
                (nr, nc) not in visited):
                    if (r, c) in atlV:
                        atlV.add((nr, nc))
                    elif (r, c) in pacV:
                        pacV.add((nr, nc))
                
                    dfs(nr, nc, visited)
            return None

        # Pacific ocean border cells
        for r in range(ROWS):
            dfs(r, 0, pacV)
        
        for c in range(COLS):
            dfs(0, c, pacV)
        
        # Atlantic ocean border cells
        for r in range(ROWS):
            dfs(r, COLS - 1, atlV)

        for c in range(COLS):
            dfs(ROWS - 1, c, atlV)
        
        # Check if the (r, c) pair exists in BOTH atlV and pacV
        for (r, c) in atlV:
            if (r, c) in pacV:
                res.append((r, c))

        return res
        
            