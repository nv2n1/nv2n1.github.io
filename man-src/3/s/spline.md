---
title: "spline(3)"
name: "spline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spline/"
description: "spline – Draws a Bezier spline using four control points. Allegro game programming library."
---

<p>spline – Draws a Bezier spline using four control points. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void spline(BITMAP *bmp, const int points[8], int color);</code></pre><h2>DESCRIPTION</h2>
<p>Draws a Bezier spline using the four control points specified in the points array. Read the description of calc_spline() for information on how to build the points array.</p>
 <h2>SEE ALSO</h2>
<p><b>calc_spline</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>makecol</b>(3alleg4), <b>exspline</b>(3alleg4)</p>
