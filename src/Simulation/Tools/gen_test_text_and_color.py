"""Generate test text and color data for VRAM."""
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

print_at("Black text on white background", 0, 0, BLACK, WHITE)
print_at("Red on black", 0, 1, RED, BLACK)

print_at("BLUE", 0, 2, BLUE, BLACK)
print_at("GREEN" , 0, 3, GREEN, BLACK)
print_at("CYAN" , 0, 4, CYAN, BLACK)
print_at("RED" , 0, 5, RED, BLACK)
print_at("MAGENTA" , 0, 6, MAGENTA, BLACK)
print_at("BROWN" , 0, 7, BROWN, BLACK)
print_at("LIGHT_GRAY" , 0, 8, LIGHT_GRAY, BLACK)
print_at("DARK_GRAY" , 0, 9, DARK_GRAY, BLACK)
print_at("LIGHT_BLUE" , 0, 10, LIGHT_BLUE, BLACK)
print_at("LIGHT_GREEN" , 0, 11, LIGHT_GREEN, BLACK)
print_at("LIGHT_CYAN" , 0, 12, LIGHT_CYAN, BLACK)
print_at("LIGHT_RED" , 0, 13, LIGHT_RED, BLACK)
print_at("LIGHT_MAGENTA" , 0, 14, LIGHT_MAGENTA, BLACK)
print_at("YELLOW" , 0, 15, YELLOW, BLACK)
print_at("WHITE" , 0, 16, WHITE, BLACK)


with open("./src/digital/data/VRAM.bin", "wb") as file:
    file.write(data)
    file.close()

# file = open("./src/digital/data/RAM_color.bin", "wb")
# file.write(colorData)
# file.close()