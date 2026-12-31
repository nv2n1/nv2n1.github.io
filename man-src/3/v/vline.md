---
title: "vline(3)"
name: "vline"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vline/"
description: "vline – Draws a vertical line onto the bitmap. Allegro game programming library."
---

<p>vline – Draws a vertical line onto the bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void vline(BITMAP *bmp, int x, int y1, int y2, int color);</code></pre><h2>DESCRIPTION</h2>
<p>Draws a vertical line onto the bitmap, from point (x, y1) to (x, y2).</p>
<p>Note: vline() is implemented as an alias to another function. See ALLEGRO_NO_VHLINE_ALIAS in the `Differences between platforms' section for details.</p>
 <h2>SEE ALSO</h2>
<p><b>hline</b>(3alleg4), <b>line</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>makecol</b>(3alleg4), <b>exrgbhsv</b>(3alleg4), <b>exscroll</b>(3alleg4), <b>extruec</b>(3alleg4)</p>
