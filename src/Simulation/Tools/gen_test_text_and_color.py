"""Generate test text and color data for VRAM."""
import os
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

BLACK = 0
BLUE = 1
GREEN = 2
CYAN = 3
RED = 4
MAGENTA = 5
BROWN = 6
LIGHT_GRAY = 7
DARK_GRAY = 8
LIGHT_BLUE = 9
LIGHT_GREEN = 10
LIGHT_CYAN = 11
LIGHT_RED = 12
LIGHT_MAGENTA = 13
YELLOW = 14
WHITE = 15


SCREEN_SIZE_X = 80
SCREEN_SIZE_Y = 30

data = bytearray(SCREEN_SIZE_X * SCREEN_SIZE_Y * 2)

def print_at(text, x, y, fg_color, bg_color):
   """Print text at specified position with foreground and background colors."""
   for ch in text:
      addr = (y * SCREEN_SIZE_X + x) << 1
      data[addr] = ord(ch)
      addr += 1
      data[addr] = (bg_color << 4) | fg_color
      x += 1

for y in range(SCREEN_SIZE_Y):
    for x in range(SCREEN_SIZE_X):
        print_at(" ", x, y, WHITE, BLUE)

# print "A" at position 0 and 79 on 30 lines, with different colors
# for y in range(SCREEN_SIZE_Y):
#     print_at("AB", 0, y, WHITE, BLACK)
#     print_at("BA", SCREEN_SIZE_X - 2, y, RED, BLACK)

# print_at("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz...........................A",
#           0, 0, WHITE, BLACK)
# print_at("AA                                                                            AA",
#           0, 1, RED, BLACK)
# print_at("Red on black", 0, 1, RED, BLACK)
# print_at("Black text on white background", 0, 2, BLACK, WHITE)
# print_at("BLUE", 0, 3, BLUE, BLACK)
# print_at("GREEN" , 0, 4, GREEN, BLACK)
# print_at("CYAN" , 0, 5, CYAN, BLACK)
# print_at("RED" , 0, 6, RED, BLACK)
# print_at("MAGENTA" , 0, 7, MAGENTA, BLACK)
# print_at("BROWN" , 0, 8, BROWN, BLACK)
# print_at("LIGHT_GRAY" , 0, 9, LIGHT_GRAY, BLACK)
# print_at("DARK_GRAY" , 0, 10, DARK_GRAY, BLACK)
# print_at("LIGHT_BLUE" , 0, 11, LIGHT_BLUE, BLACK)
# print_at("LIGHT_GREEN" , 0, 12, LIGHT_GREEN, BLACK)
# print_at("LIGHT_CYAN" , 0, 13, LIGHT_CYAN, BLACK)
# print_at("LIGHT_RED" , 0, 14, LIGHT_RED, BLACK)
# print_at("LIGHT_MAGENTA" , 0, 15, LIGHT_MAGENTA, BLACK)
# print_at("YELLOW" , 0, 16, YELLOW, BLACK)
# print_at("WHITE" , 0, 17, WHITE, BLACK)


with open(os.path.join(_SCRIPT_DIR, "..", "Data", "VRAM.bin"), "wb") as file:
    file.write(data)
    file.close()

# file = open("./src/digital/data/RAM_color.bin", "wb")
# file.write(colorData)
# file.close()