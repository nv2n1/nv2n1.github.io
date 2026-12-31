---
title: "quad3d_f(3)"
name: "quad3d_f"
section: "3"
letter: "q"
url: "/docs/linux/man/3-quad3d_f/"
description: "quad3d, quad3d_f – Draws a 3d quad onto the specified bitmap. Allegro game programming library."
---

<p>quad3d, quad3d_f – Draws a 3d quad onto the specified bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void quad3d(BITMAP *bmp, int type, BITMAP *tex, V3D *v1, *v2, *v3, *v4);
void quad3d_f(BITMAP *bmp, int type, BITMAP *tex, V3D_f *v1, *v2, *v3, *v4);</code></pre><h2>DESCRIPTION</h2>
<p>Draw 3d quads, using either fixed or floating point vertex structures. These are equivalent to calling polygon3d(bmp, type, tex, 4, v[]) or polygon3d_f(bmp, type, tex, 4, v[]).</p>
<p>Read the beginning of chapter &quot;Polygon rendering&quot; for a list of rendering types you can use with this function.</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>triangle3d</b>(3alleg4), <b>ex3d</b>(3alleg4)</p>
