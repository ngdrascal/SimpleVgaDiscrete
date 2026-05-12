## Component Hierarchy for Simulation
  - Main
    - VgaSync
      - Horizontal
        - Counter10Bits
        - HSignals
      - Vertical
        - Counter10Bits
        - VSignals
    - CPSignals
      - CPHorizontal
        - CPCounterH
        - CPSignalsH
      - CPVertical
        - CPCounterV
        - CPSignalsV
    - PixelGenerator
      - CalcVRamAddr
        - Add12Bits
      - Mult2x12
      - ColorMapROM

## Main
<img src="../../images/simulation/Main.png" alt="Top level circuit">
This is the top level block diagram of the circuit design.  The VGASync block is responsible for generating the
signals needed by both the monitor (HSYNC and VSYNC) and by the PixelGenerator sub-circuit.

  - INPUTS:
    - PIXELCLK: the pixel clock drives all timing for the circuit.
  - OUTPUTS:
    - BeamX: the X (left to right) coordinate of the CRT beam (0..799).  10 bits wide.
    - BeamY: the Y (top to bottom) coordinate of the CRT beam (0..524).  10 bits wide.
    - BLANK: is active (low) when the beam is not in the visible area of the screen.  (i.e. - front porch, back porch, and sync areas)
    - LOADCH: is active for 
    - HSYNC: is active (low) for 96 pixels.  This tells the monitor should do a horizontal retrace.
    - VSYNC: is active (low) for 2 pixels.  This tells the monitor to do a verticle retrace.

The PixelGenerator block responsible for generating a stream of pixel color data.
  - INPUTS
    PIXELCLK: since the simulation cannot run at full speed (25.175MHz)
  - OUTPUTS:
    - R: red color value, 2 bits
    - G: green color value, 2 bits
    - B: blue color value, 2 bits
## VgaSync
<img src="../../images/simulation/VgaSync.png" alt="VGA sync signals circuit">

## Horizontal
<img src="../../images/simulation/Horizontal.png" alt="VGA sync signals circuit">

## HSignals
<img src="../../images/simulation/HSignals.png" alt="VGA sync signals circuit" height="60%" width="60%">

## Vertical
<img src="../../images/simulation/Vertical.png" alt="VGA sync signals circuit">

## VSignals
<img src="../../images/simulation/VSignals.png" alt="VGA sync signals circuit" height="60%" width="60%">

## PixelGenerator
<img src="../../images/simulation/PixelGenerator.png" alt="VGA sync signals circuit">

## CalcVRamAddr
<img src="../../images/simulation/CalcVRamAddr.png" alt="VGA sync signals circuit">

## Add12Bits
<img src="../../images/simulation/Add12Bits.png" alt="VGA sync signals circuit" height="50%" width="50%">

