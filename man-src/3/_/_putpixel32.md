---
title: "_putpixel32(3)"
name: "_putpixel32"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_putpixel32/"
description: "_putpixel, _putpixel15, _putpixel16, _putpixel24, _putpixel32 – Faster specific version of putpixel(). Allegro game programming library."
---

<p>_putpixel, _putpixel15, _putpixel16, _putpixel24, _putpixel32 – Faster specific version of putpixel(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void _putpixel(BITMAP *bmp, int x, int y, int color);
void _putpixel15(BITMAP *bmp, int x, int y, int color);
void _putpixel16(BITMAP *bmp, int x, int y, int color);
void _putpixel24(BITMAP *bmp, int x, int y, int color);
void _putpixel32(BITMAP *bmp, int x, int y, int color);</code></pre><h2>DESCRIPTION</h2>
<p>Like the regular putpixel(), but much faster because they are implemented as an inline assembler functions for specific color depths. These won't work in mode-X graphics modes, don't perform any clipping (they will crash if you try to draw outside the bitmap!), and ignore the drawing mode.</p>
 <h2>SEE ALSO</h2>
<p><b>putpixel</b>(3alleg4), <b>makecol</b>(3alleg4)</p>
