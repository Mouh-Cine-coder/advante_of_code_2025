from day9 import Day9
day = Day9()

tiles = day.get_data('data.txt')


################## PART ONE ##################
# la = day.largest_area(points)
# print(la)
##############################################


################## PART Two ##################
# compress 2D coordonates
compressed_coordinates = day.compressed_coordinates(tiles)
compressed_grid = day.compressed_grid(tiles, compressed_coordinates)

# print(tiles)
# day.blank_grid(4, 4)
# print(compressed_tiles)

# for arr in compressed_grid:
#     print("".join(arr))

final_grid = day.filling_between_red_tiles(tiles, compressed_coordinates, compressed_grid)

# print("===========================================")

# for arr in final_grid:
#     print("".join(arr))
    
    
flooded_grid = day.flood_fill(final_grid)

# print("===========================================")

# for arr in final_grid:
#     print("".join(arr))
    
print(day.largest_rectangle(tiles, compressed_coordinates, flooded_grid))
##############################################