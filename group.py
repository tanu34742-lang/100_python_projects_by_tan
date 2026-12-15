class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        rows, cols = len(land), len(land[0])
        result = []
        
        for r1 in range(rows):
            for c1 in range(cols):
                # Check if (r1, c1) is the top-left corner of a farmland group
                if land[r1][c1] == 1:
                    is_top_edge = (r1 == 0 or land[r1 - 1][c1] == 0)
                    is_left_edge = (c1 == 0 or land[r1][c1 - 1] == 0)
                    
                    if is_top_edge and is_left_edge:
                        r2, c2 = r1, c1
                        
                        # Expand downward to find the bottom row
                        while r2 + 1 < rows and land[r2 + 1][c1] == 1:
                            r2 += 1
                            
                        # Expand rightward to find the rightmost column
                        while c2 + 1 < cols and land[r1][c2 + 1] == 1:
                            c2 += 1
                            
                        result.append([r1, c1, r2, c2])
                        
        return result
