---
title: "XpmCreateImageFromXpmImage(3)"
name: "xpmcreateimagefromxpmimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpmcreateimagefromxpmimage/"
description: "XpmCreateImage – create an XImage from an XPM"
---

<p>XpmCreateImage – create an XImage from an XPM</p> <h2>SYNOPSIS</h2>
<pre><code>int XpmCreateImageFromData(Display *display, char **data,
XImage **image_return, XImage **shapeimage_return,
XpmAttributes *attributes);
int XpmCreateImageFromBuffer(Display *display, char *buffer,
XImage **image_return, XImage **shapeimage_return,
XpmAttributes *attributes);
int XpmCreateImageFromXpmImage(Display *display,  XpmImage *image,
XImage *image_return, XImage *shapeimage_return,
XpmAttributes *attributes);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the location of the data.</dd> 
<dt><i>image_return</i></dt> 
<dd>Returns the image which is created.</dd> 
<dt><i>shapeimage_return</i></dt> 
<dd>Returns the shape mask image which is created if the color None is used.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the location of a structure to get and store information (or NULL).</dd> 
<dt><i>shapeimage</i></dt> 
<dd>Specifies the shape mask image which is created if any.  </dd>
</dl> <h2>DESCRIPTION</h2> <h3>XpmCreateImageFromData</h3>
<p>To create an XImage from an XPM data, use <b>XpmCreateImageFromData</b>().</p>
<p>The <b>XpmCreateImageFromData</b>() function allows you to include in your C program an XPM file which was written out by functions such as <b>XpmWriteFileFromImage</b>(3) or <b>XpmWriteFileFromPixmap</b>(3) without reading in the file. <b>XpmCreateImageFromData</b>() exactly works as <b>XpmReadFileToImage</b>(3) does and returns the same way. It just reads data instead of a file. Here again, it is the caller’s responsibility to free the returned images, the colors, and possibly the data returned into the XpmAttributes structure.</p>
 <h3>XpmCreateImageFromBuffer</h3>
<p>To create an XImage from an XPM buffer, use <b>XpmCreateImageFromBuffer</b>(). The <b>XpmCreateImageFromBuffer</b>() function works the same way as <b>XpmReadFileToImage</b>(3), it just parses the buffer instead of the file. Be aware that the feature provided on some systems by <b>XpmReadFileToImage</b>(3) to deal with compressed files is not available here.</p>
 <h3>XpmCreateImageFromXpmImage</h3>
<p>To create an XImage from an XpmImage, use <b>XpmCreateImageFromXpmImage</b>(). From the given XpmImage and XpmAttributes if not NULL, <b>XpmCreateImageFromXpmImage</b>() allocates colors and creates X images following the same mechanism as <b>XpmReadFileToImage</b>(3). When finished the caller must free the images using <b><a href="/docs/linux/man/3-xdestroyimage/">XDestroyImage</a></b>(3), the colors using <b><a href="/docs/linux/man/3-xfreecolors/">XFreeColors</a></b>(3), and possibly the data returned into the XpmAttributes using <b>XpmFreeAttributes</b>(3).</p>
 <h2>SEE ALSO</h2>
<p><b>XpmFreeAttributes</b>(3), <b>XpmReadFileToImage</b>(3)</p>
