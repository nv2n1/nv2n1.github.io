---
title: "XpmCreateXpmImageFromPixmap(3)"
name: "xpmcreatexpmimagefrompixmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpmcreatexpmimagefrompixmap/"
description: "XpmCreateXpmImage – create an Xpm image"
---

<p>XpmCreateXpmImage – create an Xpm image</p> <h2>SYNOPSIS</h2>
<pre><code>int XpmCreateXpmImageFromData(char **data, XpmImage *image,
XpmInfo *info);
int XpmCreateXpmImageFromBuffer(char *buffer, XpmImage *image,
XpmInfo *info);
int XpmCreateXpmImageFromImage(Display *display,
XImage *image, XImage *shapeimage,
XpmImage *xpmimage, XpmAttributes *attributes);
int XpmCreateXpmImageFromPixmap(Display *display,
Pixmap *pixmap, Pixmap *shapemask,
XpmImage *xpmimage, XpmAttributes *attributes);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Specifies the location of the data.</dd> 
<dt><i>image</i></dt> 
<dd>Specifies the image structure location.</dd> 
<dt><i>info</i></dt> 
<dd>Specifies the location of an XpmInfo structure to get and store information (or NULL).</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>image</i></dt> 
<dd>Specifies the X image used as the source.</dd> 
<dt><i>shapeimage</i></dt> 
<dd>Specifies the shape mask image, if any.</dd> 
<dt><i>xpmimage</i></dt> 
<dd>Specifies the XPM image which is created.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the location of a structure containing information (or NULL).  </dd>
</dl> <h2>DESCRIPTION</h2> <h3>XpmCreateXpmImageFromBuffer</h3>
<p>To create an XpmImage from an XPM buffer, use <b>XpmCreateXpmImageFromBuffer</b>(). The <b>XpmCreateXpmImageFromBuffer</b>() function reads the given buffer to fill in the given XpmImage structure. If the buffer does not contain valid XPM data, it returns <b>XpmFileInvalid</b>. If insufficient working storage is allocated, it returns <b>XpmNoMemory</b>. On success it returns <b>XpmSuccess</b>. If the passed XpmInfo structure pointer is not NULL, <b>XpmCreateXpmImageFromBuffer</b>() looks for the following attributes: XpmReturnComments and XpmReturnExtensions, and sets possibly the XpmHotspot attribute when returning. As specified in the table (page 28), if the data related to the attributes XpmReturnComments and XpmReturnExtensions cannot be returned as requested because of insufficient memory storage, <b>XpmCreateXpmImageFromBuffer</b>() will change the valuemask to mention this and will try to continue. So the caller should check on this before accessing requested data.</p>
<p>Note: The valuemask of the passed XpmInfo structure must be set to some valid value, at least zero, otherwise unpredictable errors can occur.</p>
 <h3>XpmCreateXpmImageFromData</h3>
<p>To create an XpmImage from an XPM data, use <b>XpmCreateXpmImageFromData</b>(). <b>XpmCreateXpmImageFromData</b>() fills in the given XpmImage structure from the given data. If the data does not contain valid XPM data, it returns <b>XpmFileInvalid</b>. If insufficient working storage is allocated, it returns <b>XpmNoMemory</b>. On success it returns <b>XpmSuccess</b>. If the passed XpmInfo structure pointer is not NULL, <b>XpmCreateXpmImageFromData</b>() looks for the following attributes: XpmReturnExtensions, and sets possibly the XpmHotspot attribute when returning. As specified in the table (page 28), if the data related to the attribute XpmReturnExtensions cannot be returned as requested because of insufficient memory storage, <b>XpmCreateXpmImageFromData</b>() will change the valuemask to mention this and will try to continue. So the caller should check on this before accessing requested data.</p>
<p>Note: The valuemask of the passed XpmInfo structure must be set to some valid value, at least zero, otherwise unpredictable errors can occur.</p>
 <h3>XpmCreateXpmImageFromImage</h3>
<p>To create an XpmImage from an XImage, use <b>XpmCreateXpmImageFromImage</b>(). From the given X images and XpmAttributes if not NULL, <b>XpmCreateXpmImageFromImage</b>() creates an XpmImage following the same mechanism as <b>XpmWriteFileFromImage</b>(3).</p>
 <h3>XpmCreateXpmImageFromPixmap</h3>
<p>To create an XpmImage from a Pixmap, use <b>XpmCreateXpmImageFromPixmap</b>(). From the given pixmaps and XpmAttributes if not NULL, <b>XpmCreateXpmImageFromPixmap</b>() gets the related XImages by calling XGetImage, then it gives them to <b>XpmCreateXpmImageFromImage</b>() to create an XpmImage which is returned to <i>xpmimage</i>. Finally it destroys the created X images using <b><a href="/docs/linux/man/3-xdestroyimage/">XDestroyImage</a></b>(3).</p>

 <h2>SEE ALSO</h2>
<p><b>XpmFreeXpmImage</b>(3), <b>XpmReadFileToBuffer</b>(3), <b>XpmReadFileToData</b>(3), <b>XpmReadFileToImage</b>(3), <b>XpmReadFileToPixmap</b>(3), <b>XpmWriteFileFromImage</b>(3)</p>
