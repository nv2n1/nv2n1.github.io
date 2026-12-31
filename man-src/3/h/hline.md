---

title: "hline(3)"
name: "hline"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hline/"
description: "hline – Draws a horizontal line onto the bitmap. Allegro game programming library."
---

<p>hline – Draws a horizontal line onto the bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void hline(BITMAP *bmp, int x1, int y, int x2, int color);</code></pre><h2>DESCRIPTION</h2>
<p>Draws a horizontal line onto the bitmap, from point (x1, y) to (x2, y).</p>
<p>Note: hline() is implemented as an alias to another function. See ALLEGRO_NO_VHLINE_ALIAS in the `Differences between platforms' section for details.</p>
 <h2>SEE ALSO</h2>
<p><b>vline</b>(3alleg4), <b>line</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>makecol</b>(3alleg4), <b>exsprite</b>(3alleg4)</p>
