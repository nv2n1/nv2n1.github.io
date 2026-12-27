---
title: "XpmCreateBufferFromXpmImage(3)"
name: "xpmcreatebufferfromxpmimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpmcreatebufferfromxpmimage/"
description: "XpmCreateBuffer – create an XPM Buffer"
---

<p>XpmCreateBuffer – create an XPM Buffer</p>
 <h2>SYNOPSIS</h2>
<pre><code>int XpmCreateBufferFromImage(Display *display , char **buffer_return,
XImage *image, XImage *shapeimage, XpmAttributes *attributes);
int XpmCreateBufferFromPixmap(Display *display, char **buffer_return,
Pixmap pixmap, Pixmap shapemask, XpmAttributes *attributes);
int XpmCreateBufferFromXpmImage(char **buffer_return, XpmImage *image,
XpmInfo *info);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>buffer_return</i></dt> 
<dd>Returns the buffer which is created.</dd> 
<dt><i>image</i></dt> 
<dd>Specifies the image.</dd> 
<dt><i>shapeimage</i></dt> 
<dd>Specifies the shape mask image.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the location of a structure containing information (or NULL).</dd> 
<dt><i>info</i></dt> 
<dd>Specifies the location of a structure to get possible information (or NULL).  </dd>
</dl> <h2>DESCRIPTION</h2> <h3>XpmCreateBufferFromPixmap</h3>
<p><b>XpmCreateBufferFromPixmap</b>() creates an XPM buffer from a Pixmap. The <b>XpmCreateBufferFromPixmap</b>() function works as <b>XpmWriteFileFromPixmap</b>(3), it just calls <b>XpmCreateBufferFromImage</b>() instead of <b>XpmWriteFileFromImage</b>(3). Once again, the caller should free the buffer using <b>XpmFree</b>(3) when finished.</p>
<p>As a convenience, the <b>XpmReadFileToBuffer</b>(3) and <b>XpmWriteFileFromBuffer</b>(3) functions are provided to copy a file to a buffer and to write a file from a buffer. Thus for instance one may decide to use <b>XpmCreateBufferFromPixmap</b>(), <b>XpmWriteFileFromBuffer</b>(3), and <b>XpmFree</b>(3) instead of <b>XpmWriteFileFromPixmap</b>(3). On some systems this may lead to a performance improvement, since the processing will be performed in memory, but it uses more memory.</p>
 <h3>XpmCreateBufferFromImage</h3>
<p>The <b>XpmCreateBufferFromImage</b>() function works as <b>XpmWriteFileFromImage</b>(3), it just writes to a malloc’ed buffer instead of to a file. The caller should free the buffer using <b>XpmFree</b>(3) when finished.</p>
 <h3>XpmCreateBufferFromXpmImage.</h3>
<p>To create an XPM buffer from an XpmImage, use <b>XpmCreateBufferFromXpmImage</b>(). The <b>XpmCreateBufferFromXpmImage</b>() function writes out the given image to a single block malloc’ed buffer in XPM format. If insufficient working storage is allocated, it returns <b>XpmNoMemory</b>, and returns <b>XpmSuccess</b> on success. If the passed XpmInfo structure pointer is not NULL, <b>XpmCreateBufferFromXpmImage</b>() looks for the following attributes: XpmComments, XpmExtensions, and XpmHotspot, and writes the related information out as well. The caller should free the buffer using <b>XpmFree</b>(3) when finished.</p>
 <h2>SEE ALSO</h2>
<p><b>XpmFree</b>(3), <b>XpmWriteFileFromBuffer</b>(3), <b>XpmWriteFileFromImage</b>(3), <b>XpmWriteFileFromPixmap</b>(3)</p>
