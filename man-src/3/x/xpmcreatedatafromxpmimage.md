---
title: "XpmCreateDataFromXpmImage(3)"
name: "xpmcreatedatafromxpmimage"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpmcreatedatafromxpmimage/"
description: "XpmCreateData – create an Data structure"
---

<p>XpmCreateData – create an Data structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>int XpmCreateDataFromImage(Display *display, char ***data_return,
XImage *image, XImage *shapeimage, XpmAttributes *attributes);
int XpmCreateDataFromPixmap(Display *display, char ***data_return,
Pixmap pixmap, Pixmap shapemask, XpmAttributes *attributes);
int XpmCreateDataFromXpmImage(char ***data_return, XpmImage *image,
XpmInfo *info);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>data_return</i></dt> 
<dd>Returns the data which is created.</dd> 
<dt><i>pixmap</i></dt> 
<dd>Specifies the pixmap.</dd> 
<dt><i>shapemask</i></dt> 
<dd>Specifies the shape mask pixmap.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the location of a structure containing information (or NULL).</dd> 
<dt><i>info</i></dt> 
<dd>Specifies the location of a structure to get information.</dd> 
<dt><i>image</i></dt> 
<dd>Specifies the image  </dd>
</dl> <h2>DESCRIPTION</h2> <h3>XpmCreateDataFromImage</h3>
<p>In some cases, one may want to create an XPM data from an XImage, to do so use <b>XpmCreateDataFromImage</b>(). The <b>XpmCreateDataFromImage</b>() function exactly works as <b>XpmWriteFileFromImage</b>(3) does and returns the same way. It just writes to a single block malloc’ed data instead of to a file. It is the caller’s responsibility to free the data, using <b>XpmFree</b>(3) when finished.</p>
 <h3>XpmCreateDataFromPixmap</h3>
<p><b>XpmCreateDataFromPixmap</b>() creates an XPM data from a Pixmap. The <b>XpmCreateDataFromPixmap</b>() function uses <b><a href="/docs/linux/man/3-xgetimage/">XGetImage</a></b>(3) to get from the given pixmaps the related X images which are passed to <b>XpmCreateDataFromImage</b>(). Then it destroys the created images using <b><a href="/docs/linux/man/3-xdestroyimage/">XDestroyImage</a></b>(3). <b>XpmCreateDataFromPixmap</b>() returns the same errors as <b>XpmCreateDataFromImage</b>().</p>
 <h3>XpmCreateDataFromXpmImage</h3>
<p><b>XpmCreateDataFromXpmImage</b>() creates an XPM data from an XpmImage. The <b>XpmCreateDataFromXpmImage</b>() function writes out the given image to a single block malloc’ed data in XPM format. If insufficient working storage is allocated, it returns <b>XpmNoMemory</b>, and returns <b>XpmSuccess</b> on success. If the passed XpmInfo structure pointer is not NULL, <b>XpmCreateDataFromXpmImage</b>() looks for the following attributes: XpmExtensions, and XpmHotspot, and writes the related information out as well. It is the caller’s responsibility to free the data, using <b>XpmFree</b>(3) when finished.</p>
 <h2>SEE ALSO</h2>
<p><b>XpmFree</b>(3), <b>XpmWriteFileFromImage</b>(3)</p>
