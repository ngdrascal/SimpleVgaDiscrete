"""Generate separate horizontal and vertical VGA timing ROM images.

Output files:
- h_timing_rom.bin (addressed by horizontal counter, 0..1023)
- v_timing_rom.bin (addressed by vertical counter, 0..1023)

All outputs are active-low signals. A cleared bit (0) means signal asserted.
"""

from pathlib import Path

H_ROM_FILE = "h_timing_rom.bin"
V_ROM_FILE = "v_timing_rom.bin"
ROM_SIZE = 1 << 10  # 10-bit address space
OUTPUT_DIR = Path(__file__).resolve().parent

H_MAX = 799
V_MAX = 524

# Horizontal ROM bit assignments.
H_HSYNC = 1 << 0
H_HBLANK = 1 << 1
H_HRESET = 1 << 2
H_RDVID = 1 << 3
H_LDCH = 1 << 4

# Vertical ROM bit assignments.
V_VSYNC = 1 << 0
V_VBLANK = 1 << 1
V_VRESET = 1 << 2


def clear_if_active(value, mask, is_active_low_asserted):
    """Clear mask bit when the corresponding active-low signal is asserted."""
    if is_active_low_asserted:
        return value & ~mask
    return value

def build_horizontal_rom():
    """Build the horizontal timing ROM based on VGA timing specifications."""   
    rom = bytearray([0xFF] * ROM_SIZE)

    for x in range(H_MAX + 1):
        value = 0xFF

        # HORIZONTAL
        # hsync:	656 751 (96)
        # hblank:	640 799 (160)

        value = clear_if_active(value, H_HSYNC, 659 <= x <= 754)
        value = clear_if_active(value, H_HBLANK, 643 <= x <= 799)
        value = clear_if_active(value, H_HBLANK, 0 <= x <= 1) # wrap-around blanking
        value = clear_if_active(value, H_HRESET, x == 799)

        x_mod_8 = x % 8
        value = clear_if_active(value, H_RDVID, x_mod_8 in (0, 1, 2))
        value = clear_if_active(value, H_LDCH, x_mod_8 == 2)

        rom[x] = value


    return rom


def build_vertical_rom():
    """Build the vertical timing ROM based on VGA timing specifications."""
    rom = bytearray([0xFF] * ROM_SIZE)

    for y in range(V_MAX + 1):
        value = 0xFF

        # VERTICAL
        # vsync:	490 491 (2)
        # vblank:	480 524 (45)
        value = clear_if_active(value, V_VSYNC, 490 <= y <= 491)
        value = clear_if_active(value, V_VBLANK, 480 <= y <= 524)
        value = clear_if_active(value, V_VRESET, y == 524)

        rom[y] = value

    return rom


def main():
    """Generate the horizontal and vertical timing ROM images."""
    h_rom = build_horizontal_rom()
    v_rom = build_vertical_rom()

    with open(OUTPUT_DIR / H_ROM_FILE, "wb") as file:
        file.write(h_rom)

    with open(OUTPUT_DIR / V_ROM_FILE, "wb") as file:
        file.write(v_rom)


if __name__ == "__main__":
    main()
