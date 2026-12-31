---
title: "putpixel(3)"
name: "putpixel"
section: "3"
letter: "p"
url: "/docs/linux/man/3-putpixel/"
description: "putpixel – Writes a pixel into a bitmap. Allegro game programming library."
---

<p>putpixel – Writes a pixel into a bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void putpixel(BITMAP *bmp, int x, int y, int color);</code></pre><h2>DESCRIPTION</h2>
<p>Writes a pixel to the specified position in the bitmap, using the current drawing mode and the bitmap's clipping rectangle. Example:</p>

<pre>   putpixel(screen, 10, 30, some_color);</pre>
 <h2>SEE ALSO</h2>
<p><b>getpixel</b>(3alleg4), <b>_putpixel</b>(3alleg4), <b>drawing_mode</b>(3alleg4), <b>makecol</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>exalpha</b>(3alleg4), <b>exflame</b>(3alleg4), <b>exjoy</b>(3alleg4), <b>exstars</b>(3alleg4), <b>exswitch</b>(3alleg4)</p>
