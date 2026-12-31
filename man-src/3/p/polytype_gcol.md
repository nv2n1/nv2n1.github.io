---
title: "polytype_gcol(3)"
name: "polytype_gcol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polytype_gcol/"
description: "POLYTYPE_GCOL – Polygon rendering mode type Allegro game programming library."
---

<p>POLYTYPE_GCOL – Polygon rendering mode type Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define POLYTYPE_GCOL</code></pre><h2>DESCRIPTION</h2>
<p>A single-color gouraud shaded polygon. The colors for each vertex are taken from the `c' value, and interpolated across the polygon. This is very fast, but will only work in 256-color modes if your palette contains a smooth gradient between the colors. In truecolor modes it interprets the color as a packed, display-format value as produced by the makecol() function.</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>makecol</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
