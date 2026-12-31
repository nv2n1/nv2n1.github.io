---
title: "rgb_map(3)"
name: "rgb_map"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rgb_map/"
description: "rgb_map – Look up table to speed up reducing RGB values to palette colors. Allegro game programming library."
---

<p>rgb_map – Look up table to speed up reducing RGB values to palette colors. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern RGB_MAP *rgb_map;</code></pre><h2>DESCRIPTION</h2>
<p>To speed up reducing RGB values to 8-bit paletted colors, Allegro uses a 32k lookup table (5 bits for each color component). You must set up this table before using the gouraud shading routines, and if present the table will also vastly accelerate the makecol8() and some create_*_table() functions. RGB tables can be precalculated with the rgbmap utility, or generated at runtime with create_rgb_table().</p>
 <h2>SEE ALSO</h2>
<p><b>create_rgb_table</b>(3alleg4), <b>makecol8</b>(3alleg4), <b>create_trans_table</b>(3alleg4), <b>create_light_table</b>(3alleg4), <b>create_color_table</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>excolmap</b>(3alleg4), <b>exrgbhsv</b>(3alleg4), <b>exshade</b>(3alleg4), <b>extrans</b>(3alleg4)</p>
