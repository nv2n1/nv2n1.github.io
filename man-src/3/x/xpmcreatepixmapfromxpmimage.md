---
title: "XpmCreatePixmapFromXpmImage(3)"
name: "xpmcreatepixmapfromxpmimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpmcreatepixmapfromxpmimage/"
description: "XpmCreatePixmap – create a pixmap"
---

<p>XpmCreatePixmap – create a pixmap</p> <h2>SYNOPSIS</h2>
<pre><code>int XpmCreatePixmapFromData(Display *display, Drawable d,
char **data, Pixmap *pixmap_return, Pixmap *shapemask_return,
XpmAttributes *attributes);
int XpmCreatePixmapFromBuffer(Display *display, Drawable d,
char *buffer, Pixmap *pixmap_return, Pixmap *shapemask_return,
XpmAttributes *attributes);
int XpmCreatePixmapFromXpmImage(Display *display, Drawable d,
XpmImage *image, Pixmap *pixmap_return, Pixmap *shapemask_return,
XpmAttributes *attributes);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>d</i></dt> 
<dd>Specifies which screen the pixmap is created on.</dd> 
<dt><i>buffer</i></dt> 
<dd>Specifies the location of the buffer.</dd> 
<dt><i>pixmap_return</i></dt> 
<dd>Returns the pixmap which is created if the color None.</dd> 
<dt><i>shapemask_return</i></dt> 
<dd>Returns the shape mask pixmap which is created if the color None is used.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the location of a structure to get and store information.</dd> 
<dt><i>image</i></dt> 
<dd>Specifies the XpmImage.  </dd>
</dl> <h2>DESCRIPTION</h2> <h3>XpmCreatePixmapFromData</h3>
<p>To create a Pixmap from an XPM data, use <b>XpmCreatePixmapFromData</b>(). The <b>XpmCreatePixmapFromData</b>() function creates X images using <b>XpmCreateImageFromData</b>(3) and thus returns the same errors. In addition on success it then creates the related pixmaps, using <b><a href="/docs/linux/man/3-xputimage/">XPutImage</a></b>(3), which are returned to <i>pixmap_return</i> and <i>shapemask_return</i> if not NULL, and finally destroys the created images using <b><a href="/docs/linux/man/3-xdestroyimage/">XDestroyImage</a></b>(3). Do not forget to free the returned pixmaps, the colors, and possibly the data returned into the XpmAttributes structure when done.</p>
 <h3>XpmCreatePixmapFromBuffer</h3>
<p>To create a Pixmap from an XPM buffer, use <b>XpmCreatePixmapFromBuffer</b>(). The <b>XpmCreatePixmapFromBuffer</b>() function works the same way as <b>XpmReadFileToPixmap</b>(3), it just calls <b>XpmCreateImageFromBuffer</b>(3) instead of <b>XpmReadFileToImage</b>(3).</p>
 <h3>XpmCreatePixmapFromXpmImage</h3>
<p><b>XpmCreatePixmapFromXpmImage</b>() creates X images calling <b>XpmCreateImageFromXpmImage</b>(3) with the given XpmImage and XpmAttributes, then it creates the related pixmaps which are returned to <i>pixmap_return</i> and <i>shapemask_return</i> using <b><a href="/docs/linux/man/3-xputimage/">XPutImage</a></b>(3). Finally it destroys the X images with <b><a href="/docs/linux/man/3-xdestroyimage/">XDestroyImage</a></b>(3). When finished the caller must free the pixmaps using <b><a href="/docs/linux/man/3-xfreepixmap/">XFreePixmap</a></b>(3), the colors using <b><a href="/docs/linux/man/3-xfreecolors/">XFreeColors</a></b>(3) or the application equivalent function when the standard Xlib functions are not used, and possibly the data returned into the XpmAttributes using <b>XpmFreeAttributes</b>(3).</p>
 <h2>SEE ALSO</h2>
<p><b>XpmCreateImageFromData</b>(3), <b>XpmCreateImageFromXpmImage</b>(3), <b>XpmFreeAttributes</b>(3), <b>XpmReadFileToPixmap</b>(3)</p>
