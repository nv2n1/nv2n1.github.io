---
title: "tk_freepixmap(3)"
name: "tk_freepixmap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_freepixmap/"
description: "Tk_GetPixmap, Tk_FreePixmap – allocate and free pixmaps"
---

<p>Tk_GetPixmap, Tk_FreePixmap – allocate and free pixmaps</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Pixmap
Tk_GetPixmap(display, d, width, height, depth)
Tk_FreePixmap(display, pixmap)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Display <i>*display</i> (in)</dt> 
<dd>X display for the pixmap.</dd> 
<dt>Drawable <i>d</i> (in)</dt> 
<dd>Pixmap or window where the new pixmap will be used for drawing.</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>Width of pixmap.</dd> 
<dt>int <i>height</i> (in)</dt> 
<dd>Height of pixmap.</dd> 
<dt>int <i>depth</i> (in)</dt> 
<dd>Number of bits per pixel in pixmap.</dd> 
<dt>Pixmap <i>pixmap</i> (in)</dt> 
<dd>Pixmap to destroy.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are identical to the Xlib procedures <b>XCreatePixmap</b> and <b>XFreePixmap</b>, except that they have extra code to manage X resource identifiers so that identifiers for deleted pixmaps can be reused in the future. It is important for Tk applications to use these procedures rather than <b>XCreatePixmap</b> and <b>XFreePixmap</b>; otherwise long-running applications may run out of resource identifiers.</p>
<p><b>Tk_GetPixmap</b> creates a pixmap suitable for drawing in <i>d</i>, with dimensions given by <i>width</i>, <i>height</i>, and <i>depth</i>, and returns its identifier. <b>Tk_FreePixmap</b> destroys the pixmap given by <i>pixmap</i> and makes its resource identifier available for reuse.</p> <h2>KEYWORDS</h2>
<p>pixmap, resource identifier</p>
