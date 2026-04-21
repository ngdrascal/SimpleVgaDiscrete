for colorNumber in range(16):
    redPct   = 2/3* (colorNumber & 4)/4 + 1/3*(colorNumber & 8)/8
    greenPct = 2/3* (colorNumber & 2)/2 + 1/3*(colorNumber & 8)/8
    bluePct  = 2/3* (colorNumber & 1)/1 + 1/3*(colorNumber & 8)/8

    BITS = 2
    MAXVALUE = 3

    red = round(MAXVALUE * redPct)
    green = round(MAXVALUE * greenPct)
    blue = round(MAXVALUE * bluePct)

    color6 = blue << 4 | green << 2 | red

    print(hex(color6))
