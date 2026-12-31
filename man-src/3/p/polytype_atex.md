---
title: "polytype_atex(3)"
name: "polytype_atex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polytype_atex/"
description: "POLYTYPE_ATEX – Polygon rendering mode type Allegro game programming library."
---

<p>POLYTYPE_ATEX – Polygon rendering mode type Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define POLYTYPE_ATEX</code></pre><h2>DESCRIPTION</h2>
<p>An affine texture mapped polygon. This stretches the texture across the polygon with a simple 2d linear interpolation, which is fast but not mathematically correct. It can look OK if the polygon is fairly small or flat-on to the camera, but because it doesn't deal with perspective foreshortening, it can produce strange warping artifacts. To see what this means, run Allegro's test program and see what happens to the polygon3d() test when you zoom in very close to the cube.</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>ex3d</b>(3alleg4)</p>
