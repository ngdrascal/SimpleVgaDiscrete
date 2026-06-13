# SimpleVgaDiscrete
A simple 640x480 pixel 80x30 character text mode only VGA adapter implemented using discrete components.

# Simulation

## 0. Overview
The circuit is a **discrete-logic VGA video controller** — a text-mode video circuit built entirely from TTL chips and PAL devices, no microprocessor. It generates a standard **640×480 @ 60 Hz VGA signal** and outputs an **80-column × 30-row character display** with 4-bit color.

<Figure>
    <img src="images/simulation/BlockDiagram.png">
    <figcaption>Figure 1: Block Diagram</figcaption>
</figure>

A big challenged faced when designing this circuit was having the characters in video RAM latched and ready to serialize just before they are needed.  This means reading the ASCII character value from video RAM, using that value to retrive one scan line of the character's glyph from the ROM, then latching that value in the parallel-to-serial shifter.

This is accomplished by having two different sub-circuits for counting pixel locations.  The first sub-circuit (PGSignals) lead the second sub-circuit (VgaSignals) on by three clock cycles.  That offest give enough time to move one row of the character's glyph (8 bits) through the pipeline.

### Component Hierarchy
```
Top
├── PGSignals
│   ├── PGHorizontal
│   ├── PGVertical
├── VgaSignals
│   ├── VSHorizontal
│   └── VSVertical
└── PixelGenerator
    └── Add12Bits
```

## 1. Top

Clocked by **PIXELCLK** (25.175 MHz in hardware, max-rate in simulation). The `PGSignals`, `VgaSignals`, and `PixelGenerator` modules are driven by this single clock. The Digital simulator's built-in `VGA` element receives the output signals and renders the display.

The `KbTestFixture` module is used to simulate a CPU writing to the video memory.

<figure>
<img src="images/simulation/Top.svg">
    <figcaption>Figure 2: Top level component connections</figcaption>
</figure>

## 2. PGSignals
Timing signals used by the Pixel Generator block in order to display the extended ASCII character on a VGA monitor.

**Inputs**
| Signal | Width | Description |
|--------|-------|-------------|
| PXLCLK | 1-bit | Square wave clocking signal. |

**Outputs:**
| Signal | Width | Description |
|--------|-------|-------------|
| BEAM<sub>X</sub> | 10-bit | Horizontal pixel position (0–799) |
| BEAM<sub>Y</sub> | 10-bit | Vertical line position (0–524) |
| RD<sub>VID</sub> | 1-bit  | Indicates the video system is reading the video RAM |
| LDCH             | 1-bit  | Strobed once every 8 pixels to load next character |
| HRSTVS           | 1-bit  | Pulses once per complete horizontal line |
| CPU/VID          | 1-bit  | High when the video circuit has control of the video RAM |

### 3.1 Horizontal sub-circuit
A three cascaded 4-bit synchronous counters (**74163**) increments BEAM<sub>X</sub> on every clock edge. It resets to 0 when it hits 799. The **PGHorizontal** sub-circuit is a combinational PAL-style logic network (targeting an **ATF22v10** in hardware) that decodes the 10-bit count into RD<sub>VID</sub>, LDCH, HRSTVS and CPU/VID using the boolean equations from the README.

LDCH is active when `x % 8 == 2` (i.e., the start of each character cell column), which is used to latch the next character from VRAM.

### 3.2 Vertical sub-circuit
Identical structure: a 10-bit counter increments BeamY each time VCLK pulses (once per line). **VSignals** is the PAL combinational block that generates VSYNC, VBLANK, and VRESET from the 10-bit line count.

<figure>
<img src="images/simulation/PGSignals.svg">
    <figcaption>Figure 3: Pixel Generator Signals</figcaption>
</figure>

## 3. VgaSignals

Produces the VGA timing signals HSYNC and VSYNC which are sent to the monitor.

**Outputs:**
| Signal | Width | Description |
|--------|-------|-------------|
| ~HSYNC | 1-bit | Active-low horizontal sync pulse |
| ~VSYNC | 1-bit | Active-low vertical sync pulse |
| ~BLANK | 1-bit | Active-low during blanking (non-visible) regions |

### VGA Timing References for 640 x 480 mode
#### Horizontal timing (800 pixels/line):
| Region | Pixels | Range |
|--------|--------|-------|
| Visible | 640 | 0–639 |
| Front porch | 16 | 640–655 |
| HSYNC | 96 | 656–751 |
| Back porch | 48 | 752–799 |

#### Vertical timing (525 lines/frame):
| Region | Lines | Range |
|--------|-------|-------|
| Visible | 480 | 0–479 |
| Front porch | 10 | 480–489 |
| VSYNC | 2 | 490–491 |
| Back porch | 33 | 492–524 |

<img src="images/simulation/VgaSignals.svg">

---

## 3. PixelGenerator — Character Pixel Data

Responsible for looking up character and color data from VRAM and serializing it into per-pixel R/G/B output.

#### CalcVRamAddr — VRAM Address Calculation

Given BeamX and BeamY, computes the 12-bit VRAM byte address:

$$\text{ADDR} = \left\lfloor \frac{\text{BeamY}}{16} \right\rfloor \times 80 + \left\lfloor \frac{\text{BeamX}}{8} \right\rfloor$$

- Division by 16 (BeamY) = bit-shift right 4 (bits [9:4] of BeamY), giving the **character row** (0–29)
- Multiplication by 80 = multiply by 64 + 16 using bit-shift splitters
- Division by 8 (BeamX) = bit-shift right 3 (bits [9:3] of BeamX), giving the **character column** (0–79)
- The two terms are summed by the **Add12Bits** block (a chain of 74283 adders)

This gives an **80×30 text grid**, with each character cell 8 pixels wide × 16 pixels tall.

#### VRAM and Font ROM

Two parallel **2864** (8K×8) ROMs/EEPROMs serve as video RAM:
- **Character VRAM**: stores the ASCII character code at each cell address
- **Color VRAM**: stores the 4-bit foreground/background color at each cell address

A **Font ROM** (another 2864) is addressed by the 8-bit character code combined with `BeamY mod 16` (the pixel row within the character cell), outputting 8 bits — one pixel-column per bit of the character glyph.

#### Serialization and Muxing

- A **74166** (8-bit parallel-to-serial shift register) latches the 8-bit font row on `LOADCH` and shifts one bit out per pixel clock, producing a single-bit "foreground/background" pixel signal.
- Two **74157** (quad 2:1 multiplexers) select either the foreground color nibble or background color nibble based on that serialized pixel bit.

#### Color Map ROM (ColorMapROM)

An **ATF22v10** programmed as a 16-entry LUT maps a 4-bit CGA-style color index to an 8-bit RGB value using:

$$R = \tfrac{2}{3} \cdot C_2 + \tfrac{1}{3} \cdot C_3, \quad G = \tfrac{2}{3} \cdot C_1 + \tfrac{1}{3} \cdot C_3, \quad B = \tfrac{2}{3} \cdot C_0 + \tfrac{1}{3} \cdot C_3$$

The 8-bit output is split into **2-bit R, 2-bit G, 2-bit B** channels.

During blanking (`~BLANK` low), all color outputs are gated to zero (black).

<img src="images/simulation/PixelGenerator.svg">

## 5. Summary

The circuit is a **discrete TTL/PAL implementation of a VGA text-mode display controller**:

- **Resolution**: 640×480 pixels, 60 Hz
- **Text grid**: 80 columns × 30 rows, 8×16 pixel characters
- **Color**: 4-bit CGA-style palette (16 colors), mapped to 6-bit RGB output (2 bits per channel)
- **Chips used**: 74163 counters, 74283 adders, 74166 shift register, 74157 muxes, ATF22v10 PAL for sync/color logic, and 2864 EEPROMs for VRAM and font storage
- **No CPU required**: the circuit autonomously scans the VRAM and generates the analog-compatible VGA signals purely in hardware