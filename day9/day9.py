from collections import deque


class Day9:
    '''
        zero indexed 
        coordinates  are like (x, y) reading from Top bottom
        
        To solve part 2 i need to understand coordinate compression
        
        
    '''
    
    def get_data(self, file_path):
            data = []
            try:
                with open(file_path, 'r') as file:
                    for line in file:
                        data.append(tuple(map(int, line.strip().split(','))))
                    
                return data
            except FileNotFoundError as e:
                print("File not found : ", e)
                
    
    ##################### Part 1 #####################
    def largest_area(self, points):
        largest_area = float('-inf')
        
        for i in range(len(points)):
            col1, row1 = points[i]
            for j in range(1, len(points)):
                col2, row2 = points[j]
                area = (abs(int(row1) - int(row2) + 1)) * (abs(int(col1) - int(col2) + 1))
                # print(f'p1{points[i]} and p2{points[j]} and area {area}')
                largest_area = max(largest_area, area)
        
        return largest_area
    
    #################################################
    
    ##################### Part 2 #####################
    def compressed_coordinates(self, tiles):
        
        xs = sorted(set(x for x, y in tiles))
        ys = sorted(set(y for x, y in tiles))

        xidx = {v: i for i, v in enumerate(xs)}
        yidx = {v: i for i, v in enumerate(ys)}
        
        return xidx, yidx
    
    
    def blank_grid(self, xs_size, ys_size):
        return [['.'] * (2 * xs_size + 1) for _ in range(2 * ys_size + 1)]
        
    
    def compressed_grid(self, tiles, compressed_tiles):
        
        # initialize with a blank grid
        xids, yids = compressed_tiles
        grid = self.blank_grid(len(xids), len(yids))
        
        for x, y in tiles:
            # print(2 * xids[x]+ 1, 2 * yids[y]+ 2)
            grid[2 * yids[y] + 1][2 * xids[x] + 1] = '#'
        
        return grid

    def filling_between_red_tiles(self, tiles, compressed_coordinates, compressed_grid):
        
        
        xidx, yidx = compressed_coordinates
        
        # After encoutring a red tile '#' keep filling with GreenTiles in the right and bottom
        for i, curr_tile in enumerate(tiles):
            # get the curr and next tiles in order
            next_tile = tiles[(i + 1) % len(tiles)]
            
            # find the tiles in the compressed grid
            r1, c1 = 2 * yidx[curr_tile[1]] + 1, 2 * xidx[curr_tile[0]] + 1
            r2, c2 = 2 * yidx[next_tile[1]] + 1, 2 * xidx[next_tile[0]] + 1
            
            # horizontal axis
            if r1 == r2:
                for c in range(min(c1, c2), max(c1, c2) + 1):
                    if compressed_grid[r1][c] == '.':
                        compressed_grid[r1][c] = 'X'
            
            elif c1 == c2:
                for r in range(min(r1, r2), max(r1, r2) + 1):
                    if compressed_grid[r][c1] == '.':
                        compressed_grid[r][c1] = 'X'

        return compressed_grid
    
    
    def flood_fill(self, final_grid):
        
        visit = deque([(0, 0)])
        # flood fill outside
        while visit:
            r, c = visit.popleft()
        
            # off the board, ignore it
            if r < 0 or r >= len(final_grid) or c < 0 or c >= len(final_grid[0]):
                continue          
        
            # wall, or already marked O, ignore it
            if final_grid[r][c] != '.':
                continue          
        
            final_grid[r][c] = 'O'
            visit.append((r - 1, c))
            visit.append((r + 1, c))
            visit.append((r, c - 1))
            visit.append((r, c + 1))
        
        return final_grid
        
       
    # finallyyyyyyyyyyyyyyyyyyyyy
    def build_prefix(self, grid):
        R, C = len(grid), len(grid[0])
        # P has one extra row and column of zeros so the formula never goes out of range
        P = [[0] * (C + 1) for _ in range(R + 1)]

        for r in range(R):
            for c in range(C):
                bad = 1 if grid[r][c] == 'O' else 0
                P[r + 1][c + 1] = bad + P[r][c + 1] + P[r + 1][c] - P[r][c]

        return P


    def largest_rectangle(self, tiles, compressed_coordinates, flooded_grid):
        xidx, yidx = compressed_coordinates
        P = self.build_prefix(flooded_grid)
        best = 0

        for i in range(len(tiles)):
            x1, y1 = tiles[i]
            r1, c1 = 2 * yidx[y1] + 1, 2 * xidx[x1] + 1

            for j in range(i + 1, len(tiles)):
                x2, y2 = tiles[j]
                r2, c2 = 2 * yidx[y2] + 1, 2 * xidx[x2] + 1

                top, bottom = min(r1, r2), max(r1, r2)
                left, right = min(c1, c2), max(c1, c2)

                outside = (P[bottom + 1][right + 1]
                        - P[top][right + 1]
                        - P[bottom + 1][left]
                        + P[top][left])

                if outside == 0:
                    area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
                    best = max(best, area)

        return best
        
    