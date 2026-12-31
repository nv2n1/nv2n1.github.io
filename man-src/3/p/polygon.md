---
title: "polygon(3)"
name: "polygon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polygon/"
description: "polygon – Draws a filled polygon. Allegro game programming library."
---

<p>polygon – Draws a filled polygon. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void polygon(BITMAP *bmp, int vertices, const int *points, int color);</code></pre><h2>DESCRIPTION</h2>
<p>Draws a filled polygon with an arbitrary number of corners. Pass the number of vertices and an array containing a series of x, y points (a total of vertices*2 values). Example:</p>

<pre>   int points[12] = { 50, 50,   100, 100,  100, 150,
                      50, 200,  0,   150,  0,   100 };
   ...
   clear_to_color(screen, makecol(255, 255, 255));
   polygon(screen, 6, points, makecol(0, 0, 0));</pre>
 <h2>SEE ALSO</h2>
<p><b>triangle</b>(3alleg4), <b>polygon3d</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>makecol</b>(3alleg4), <b>excamera</b>(3alleg4)</p>
