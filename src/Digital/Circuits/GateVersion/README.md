visible:	  0	639 (640)
fporch:		640	655 (16)
hsync:		656	751 (96)
bporch:		752 799 (48)

visible:	  0	479 (480)
fporch:		480 489 (10)
vsync:		490 491 (2)
bporch:		492 524 (33)

------------------------------------------------------------------------------------------------------------------------------------

let hsync  = (cnt9 & !cnt8 & cnt7) & (( !cnt6 & !cnt5 & cnt4) | (!cnt6 & cnt5 & !cnt4) | (!cnt6 & cnt5 & cnt4) | (cnt6 & !cnt5 & !cnt4) | (cnt6 & !cnt5 & cnt4) | (cnt6 & cnt5 & !cnt4));
let hreset = cnt9 &  cnt8 & !cnt7 & !cnt6 & !cnt5 &  cnt4 & cnt3 & cnt2 & cnt1 & cnt0;
let hblank = (cnt9 & !cnt8 &  cnt7) | (cnt9 & cnt8)
let vclk   = !hreset


Pos.		987 654 3210
------------------------
hreset		110 001 1111 (799)

hsync Start	101 001 0000 (656)
            101 010 xxxx
			101 011 xxxx
			101 100 xxxx
			101 101 xxxx
			101 110 1111 (751)
			
hblank		101 000 0000 (640)

  0 - 655: 0
656 - 751: 1
752 - 799: 0

cnt9 cnt8 cnt7 cnt6 cnt5 cnt4 cnt3 cnt2 cnt1 cnt0 hsync hreset hblank

loop(h, 800)
   bits(10, h) (ite(h < 656, 0, ite(h > 751, 0, 1))) (ite(h < 799, 0, 1)) (ite(h < 640, 0, 1))
end loop

--------------------------------------------------------------------------------------------------------------------------------------------

let vsync  = !cnt9 & cnt8 & cnt7 & cnt6 & cnt5 & !cnt4 & cnt3 & !cnt2 & cnt1;
let vreset =  cnt9 & !cnt8 & !cnt7 & !cnt6 & !cnt5 & !cnt4 & cnt3 & cnt2 & !cnt1 & !cnt0;
let vblank = (!cnt9 & cnt8 & cnt7 & cnt6 & cnt5) | (cnt9 & !cnt8 & !cnt7 & !cnt6 & !cnt5 & !cnt4 & !cnt3) | (cnt9 & !cnt8 & !cnt7 & !cnt6 & !cnt5 & !cnt4 & cnt3 & !cnt2) | (cnt9 & !cnt8 & !cnt7 &!cnt6 & !cnt5 & !cnt4 & cnt3 & cnt2 & !cnt1 & !cnt0)

Pos.		9876 543210
------------------------
vreset		1000 001100 (524)

vsync		0111 101010 (490)
			0111 101011 (491)
			
vblank		0111 1xxxxx (480)
			1000 000xxx
			1000 0010xx  (520)
			1000 001100 (524)


cnt9 cnt8 cnt7 cnt6 cnt5 cnt4 cnt3 cnt2 cnt1 cnt0 vsync vreset vblank

loop(v, 525)
   bits(10, v) (ite(v < 490, 0, ite(v > 491, 0, 1))) (ite(v < 524, 0, 1)) (ite(v < 480, 0, 1))
end loop

------------------------------------------------------------------------------------------------------------------------------------------------
let Reset80 = !(!B3 & B2 & !B1 & !B0 & A3 & A2 & A1 & A0)

00011101
let Reset30 = !(!B3 & !B2 & !B1 & B0 & A3 & A2 & !A1 & A0)

------------------------------------------------------------------------------------------------------------------------------------------------
4 bit color mapping
4-bit: C8 = (C4 << 4) | C4

red   := 2/3×(colorNumber & 4)/4 + 1/3×(colorNumber & 8)/8
green := 2/3×(colorNumber & 2)/2 + 1/3×(colorNumber & 8)/8
blue  := 2/3×(colorNumber & 1)/1 + 1/3×(colorNumber & 8)/8
