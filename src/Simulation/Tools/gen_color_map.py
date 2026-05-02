"""This script generates a color map for 16 colors, where each color is represented as a 
   6-bit value (2 bits for red, 2 bits for green, and 2 bits for blue). The output is 
   printed in hexadecimal format."""
for colorNumber in range(16):
    redPct   = 2/3* (colorNumber & 4)/4 + 1/3*(colorNumber & 8)/8
    greenPct = 2/3* (colorNumber & 2)/2 + 1/3*(colorNumber & 8)/8
    bluePct  = 2/3* (colorNumber & 1)/1 + 1/3*(colorNumber & 8)/8

    bits = 2
    max_value = 3

    red = round(max_value * redPct)
    green = round(max_value * greenPct)
    blue = round(max_value * bluePct)

    color6 = blue << 4 | green << 2 | red

    print(hex(color6))
