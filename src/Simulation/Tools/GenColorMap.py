
for colorNumber in range(16):
   redPct   = 2/3* (colorNumber & 4)/4 + 1/3*(colorNumber & 8)/8
   greenPct = 2/3* (colorNumber & 2)/2 + 1/3*(colorNumber & 8)/8
   bluePct  = 2/3* (colorNumber & 1)/1 + 1/3*(colorNumber & 8)/8

   bits = 2
   maxValue = 3

   red = round(maxValue * redPct)
   green = round(maxValue * greenPct)
   blue = round(maxValue * bluePct)

   color6 = blue << 4 | green << 2 | red

   print(hex(color6))