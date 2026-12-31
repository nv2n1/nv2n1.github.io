---
title: "polytype_atex_lit(3)"
name: "polytype_atex_lit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polytype_atex_lit/"
description: "POLYTYPE_ATEX_LIT, POLYTYPE_PTEX_LIT – Polygon rendering mode type Allegro game programming library."
---

<p>POLYTYPE_ATEX_LIT, POLYTYPE_PTEX_LIT – Polygon rendering mode type Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define POLYTYPE_ATEX_LIT
#define POLYTYPE_PTEX_LIT</code></pre><h2>DESCRIPTION</h2>
<p>Like POLYTYPE_ATEX and POLYTYPE_PTEX, but the global color_map table (for 256-color modes) or blender function (for non-MMX truecolor modes) is used to blend the texture with a light level taken from the `c' value in the vertex structure. This must only be used after you have set up the color mapping table or blender functions!</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>POLYTYPE_ATEX</b>(3alleg4), <b>POLYTYPE_PTEX</b>(3alleg4), <b>color_map</b>(3alleg4), <b>ex3d</b>(3alleg4)</p>
