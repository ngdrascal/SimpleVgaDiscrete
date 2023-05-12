import array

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


screenSizeX = 128
screenSizeY = 30

textData = bytearray(screenSizeX * screenSizeY)
colorData = bytearray(screenSizeX * screenSizeY)

def printAt(text, x, y, fgColor, bgColor):
   for ch in text:
      textData[y * screenSizeX + x] = ord(ch)
      colorData[y * screenSizeX + x] = (bgColor << 4) | fgColor
      x += 1

for i in range(screenSizeX * screenSizeY):
   colorData[i] = 0x0F

printAt("Black text on white background", 0, 0, BLACK, WHITE)
printAt("Red on black", 0, 1, RED, BLACK)

printAt("BLUE", 0, 2, BLUE, BLACK)
printAt("GREEN" , 0, 3, GREEN, BLACK)
printAt("CYAN" , 0, 4, CYAN, BLACK)
printAt("RED" , 0, 5, RED, BLACK)
printAt("MAGENTA" , 0, 6, MAGENTA, BLACK)
printAt("BROWN" , 0, 7, BROWN, BLACK)
printAt("LIGHT_GRAY" , 0, 8, LIGHT_GRAY, BLACK)
printAt("DARK_GRAY" , 0, 9, DARK_GRAY, BLACK)
printAt("LIGHT_BLUE" , 0, 10, LIGHT_BLUE, BLACK)
printAt("LIGHT_GREEN" , 0, 11, LIGHT_GREEN, BLACK)
printAt("LIGHT_CYAN" , 0, 12, LIGHT_CYAN, BLACK)
printAt("LIGHT_RED" , 0, 13, LIGHT_RED, BLACK)
printAt("LIGHT_MAGENTA" , 0, 14, LIGHT_MAGENTA, BLACK)
printAt("YELLOW" , 0, 15, YELLOW, BLACK)
printAt("WHITE" , 0, 16, WHITE, BLACK)


file = open("./src/digital/data/RAM_text.bin", "wb")
file.write(textData)
file.close()

file = open("./src/digital/data/RAM_color.bin", "wb")
file.write(colorData)
file.close()