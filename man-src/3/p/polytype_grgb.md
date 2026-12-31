---
title: "polytype_grgb(3)"
name: "polytype_grgb"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polytype_grgb/"
description: "POLYTYPE_GRGB – Polygon rendering mode type Allegro game programming library."
---

<p>POLYTYPE_GRGB – Polygon rendering mode type Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define POLYTYPE_GRGB</code></pre><h2>DESCRIPTION</h2>
<p>A gouraud shaded polygon which interpolates RGB triplets rather than a single color. In 256-color modes this uses the global rgb_map table to convert the result to an 8-bit paletted color, so it must only be used after you have set up the RGB mapping table! The colors for each vertex are taken from the `c' value, which is interpreted as a 24-bit RGB triplet (0xFF0000 is red, 0x00FF00 is green, and 0x0000FF is blue).</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>rgb_map</b>(3alleg4), <b>ex3d</b>(3alleg4)</p>
