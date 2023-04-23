
hVisable = range(0, 640)
hFrontPorch = range(640, 656)
hSync = range(656, 752)
hBackPorch = range(752, 800)

vVisable = range(0, 480)
vFrontPorch = range(480, 490)
vSync = range(490, 492)
vBackPorch = range(492, 525)

VGA_HSync = 1 << 7
VGA_VSync = 1 << 6
VGA_HBlank = 1 << 5
VGA_VBlank = 1 << 4
VGA_Blank = 1 << 3
VGA_Reset = 1 << 2

romData = bytearray(32 * 1024)  # 32Kb
for i in range(32 * 1024):
   romData[i] = 0xFF

index = 0

for y in range(525):
    vData = 0
    if y >= 480:
        vData |= VGA_VBlank
    if (y <= 480 + 10) or (y > 480 + 10 + 2):
        vData |= VGA_VSync

    for x in range(0, 800, 16):
        hData = 0
        if x >= 640:
            hData |= VGA_HBlank
        if (x <= 640) or (x > 640 + 96):
            hData |= VGA_HSync

        romData[index] = hData | vData | VGA_Reset
        if (hData & VGA_HBlank) or (vData & VGA_VBlank):
            romData[index] |= VGA_Blank
        index += 1

romData[index-1] &= ~VGA_Reset

file = open("vgarom.bin", "wb");
file.write(romData)
file.close()

