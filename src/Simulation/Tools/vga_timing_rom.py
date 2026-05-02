"""VGA timing ROM generator for 640x480 resolution."""

H_VISIBLE = range(0, 640)
H_FRONT_PORCH = range(640, 656)
H_SYNC = range(656, 752)
H_BACK_PORCH = range(752, 800)

V_VISIBLE = range(0, 480)
V_FRONT_PORCH = range(480, 490)
V_SYNC = range(490, 492)
V_BACK_PORCH = range(492, 525)

VGA_HSYNC = 1 << 7
VGA_VSYNC = 1 << 6
VGA_HBLANK = 1 << 5
VGA_VBLANK = 1 << 4
VGA_BLANK = 1 << 3
VGA_RESET = 1 << 2

ROM_DATA = bytearray(32 * 1024)  # 32Kb
for i in range(32 * 1024):
    ROM_DATA[i] = 0xFF

index = 0

for y in range(525):
    v_data = 0
    if y >= 480:
        v_data |= VGA_VBLANK
    if (y <= 480 + 10) or (y > 480 + 10 + 2):
        v_data |= VGA_VSYNC

    for x in range(0, 800, 16):
        h_data = 0
        if x >= 640:
            h_data |= VGA_HBLANK
        if (x <= 640) or (x > 640 + 96):
            h_data |= VGA_HSYNC

        ROM_DATA[index] = h_data | v_data | VGA_RESET
        if (h_data & VGA_HBLANK) or (v_data & VGA_VBLANK):
            ROM_DATA[index] |= VGA_BLANK
        index += 1

ROM_DATA[index-1] &= ~VGA_RESET

file = open("vgarom.bin", "wb")
file.write(ROM_DATA)
file.close()
