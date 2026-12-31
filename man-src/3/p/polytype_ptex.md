---
title: "polytype_ptex(3)"
name: "polytype_ptex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polytype_ptex/"
description: "POLYTYPE_PTEX – Polygon rendering mode type Allegro game programming library."
---

<p>POLYTYPE_PTEX – Polygon rendering mode type Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define POLYTYPE_PTEX</code></pre><h2>DESCRIPTION</h2>
<p>A perspective-correct texture mapped polygon. This uses the `z' value from the vertex structure as well as the u/v coordinates, so textures are displayed correctly regardless of the angle they are viewed from. Because it involves division calculations in the inner texture mapping loop, this mode is a lot slower than POLYTYPE_ATEX, and it uses floating point so it will be very slow on anything less than a Pentium (even with an FPU, a 486 can't overlap floating point division with other integer operations like the Pentium can).</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>POLYTYPE_ATEX</b>(3alleg4), <b>ex3d</b>(3alleg4)</p>
