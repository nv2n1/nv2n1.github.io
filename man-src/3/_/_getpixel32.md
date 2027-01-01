---
title: "_getpixel32(3)"
name: "_getpixel32"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_getpixel32/"
description: "_getpixel, _getpixel15, _getpixel16, _getpixel24, _getpixel32 – Faster specific version of getpixel(). Allegro game programming library."
---

<p>_getpixel, _getpixel15, _getpixel16, _getpixel24, _getpixel32 – Faster specific version of getpixel(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int _getpixel(BITMAP *bmp, int x, int y);
int _getpixel15(BITMAP *bmp, int x, int y);
int _getpixel16(BITMAP *bmp, int x, int y);
int _getpixel24(BITMAP *bmp, int x, int y);
int _getpixel32(BITMAP *bmp, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>Faster inline versions of getpixel() for specific color depths. These won't work in mode-X, and don't do any clipping, so you must make sure the point lies inside the bitmap.</p> <h2>RETURN VALUE</h2>
<p>Returns the value of the pixel in the color format you specified.</p>
 <h2>SEE ALSO</h2>
<p><b>getpixel</b>(3alleg4)</p>
