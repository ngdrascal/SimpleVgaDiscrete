### **Horizontal Sync**
|           |Start|Stop|Width|
|-----------|-----|----|-----|
|visible    |0    |639 |640  |
|front-porch|640  |655 |16   |
|hsync      |656  |751 |96   |
|back-porch |752  |799 |48   |

#### **Formulas for ATF22v10**
```
let HSync  = (x9 & !x8 & x7) & (( !x6 & !x5 & x4) | 
             (!x6 & x5 & !x4) | 
             (!x6 & x5 & x4) | 
             (x6 & !x5 & !x4) | 
             (x6 & !x5 & x4) | 
             (x6 & x5 & !x4));

let HReset = x9 &  x8 & !x7 & !x6 & !x5 &  x4 & x3 & x2 & x1 & x0;

let HBlank = (x9 & !x8 &  x7) | (x9 & x8)

let VClk   = !hreset

let LoadCh = !x0 & !x1 & !x2
```
--------------------------------------------------------------------------------
### **Verticle Sync**
|           |Start|Stop|Width|
|-----------|-----|----|-----|
|visible    |0    |479 |480  |
|front-porch|480  |489 |10   |
|vsync      |490  |491 |2    |
|back-porch |492  |524 |33   |

#### **Formulas for ATF22v10**
```
let VSync  = !y9 & y8 & y7 & y6 & y5 & !y4 & y3 & !y2 & y1;

let VReset = y9 & !y8 & !y7 & !y6 & !y5 & !y4 & y3 & y2 & !y1 & !y0;

let VBlank = (!y9 & y8 & y7 & y6 & y5) | 
             (y9 & !y8 & !y7 & !y6 & !y5 & !y4 & !y3) | 
             (y9 & !y8 & !y7 & !y6 & !y5 & !y4 & y3 & !y2) | 
             (y9 & !y8 & !y7 &!y6 & !y5 & !y4 & y3 & y2 & !y1 & !y0)
```
--------------------------------------------------------------------------------
### **4 Bit Color Mapping**
4-bit: C8 = (C4 << 4) | C4
```
red   := 2/3 × (colorNumber & 4)/4 + 1/3 × (colorNumber & 8)/8

green := 2/3 × (colorNumber & 2)/2 + 1/3 × (colorNumber & 8)/8

blue  := 2/3 × (colorNumber & 1)/1 + 1/3 × (colorNumber & 8)/8
```
