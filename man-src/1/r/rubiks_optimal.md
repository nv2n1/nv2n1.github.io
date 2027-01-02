---
title: "rubiks_optimal(1)"
name: "rubiks_optimal"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rubiks_optimal/"
description: "rubiks_optimal – optimal solver for 3x3x3 Rubik's cube"
---

<p>rubiks_optimal – optimal solver for 3x3x3 Rubik's cube</p> <h2>SYNOPSIS</h2>
<pre><code>rubiks_optimal</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>Solves a 3x3x3 Rubik's cube, entered at a prompt.</dt> 

</dl> <h2>CUBE FORMAT</h2>
<p>A solved cube is represented as</p>
<p> <br/> UF UR UB UL DF DR DB DL FR FL BR BL UFR URB UBL ULF DRF DFL DLB DBR</p>
<p>where U,D,F,B,L,R stand for up,down,front,back,left,right and the two-colored cubies are listed before the three-colored corner cubies.</p>
<p>To input a scrambled cube, first give the cubie that's in the UF location, then the cubie in the UR location, and so forth, according to this list above. For example, &quot;cube in a cube&quot; would be</p>
<p> <br/> UF UR RD RB LU LF DB DL FR UB DF BL UFR RFD RDB RBU LFU LUB DLB LDF</p>
<p>This input should all be on one line.</p>
