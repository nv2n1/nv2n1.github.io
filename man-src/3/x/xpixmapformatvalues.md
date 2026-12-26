---
title: "xpixmapformatvalues(3)"
name: "xpixmapformatvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpixmapformatvalues/"
description: "ImageByteOrder, BitmapBitOrder, BitmapPad, BitmapUnit, DisplayHeight, DisplayHeightMM, DisplayWidth, DisplayWidthMM, XListPixmapFormats, XPixmapFormatValues – image format functions and macros"
---

<p>ImageByteOrder, BitmapBitOrder, BitmapPad, BitmapUnit, DisplayHeight, DisplayHeightMM, DisplayWidth, DisplayWidthMM, XListPixmapFormats, XPixmapFormatValues – image format functions and macros</p> <h2>SYNTAX</h2>
<p>XPixmapFormatValues *XListPixmapFormats(Display *<i>display</i>, int *<i>count_return</i>);</p>
<p>int ImageByteOrder(Display *<i>display</i>);</p>
<p>int BitmapBitOrder(Display *<i>display</i>);</p>
<p>int BitmapPad(Display *<i>display</i>);</p>
<p>int BitmapUnit(Display *<i>display</i>);</p>
<p>int DisplayHeight(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int DisplayHeightMM(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int DisplayWidth(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int DisplayWidthMM(Display *<i>display</i>, int <i>screen_number</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of pixmap formats that are supported by the display.</dd> 
<dt><i>screen_number</i></dt> 
<dd>Specifies the appropriate screen number on the host server.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XListPixmapFormats</b> function returns an array of <b>XPixmapFormatValues</b> structures that describe the types of Z format images supported by the specified display. If insufficient memory is available, <b>XListPixmapFormats</b> returns NULL. To free the allocated storage for the <b>XPixmapFormatValues</b> structures, use <b>XFree</b>.</p>
<p>The <b>ImageByteOrder</b> macro specifies the required byte order for images for each scanline unit in XY format (bitmap) or for each pixel value in Z format.</p>
<p>The <b>BitmapBitOrder</b> macro returns <b>LSBFirst</b> or <b>MSBFirst</b> to indicate whether the leftmost bit in the bitmap as displayed on the screen is the least or most significant bit in the unit.</p>
<p>The <b>BitmapPad</b> macro returns the number of bits that each scanline must be padded.</p>
<p>The <b>BitmapUnit</b> macro returns the size of a bitmap's scanline unit in bits.</p>
<p>The <b>DisplayHeight</b> macro returns the height of the specified screen in pixels.</p>
<p>The <b>DisplayHeightMM</b> macro returns the height of the specified screen in millimeters.</p>
<p>The <b>DisplayWidth</b> macro returns the width of the screen in pixels.</p>
<p>The <b>DisplayWidthMM</b> macro returns the width of the specified screen in millimeters.</p> <h2>STRUCTURES</h2>
<p>The <b>XPixmapFormatValues</b> structure provides an interface to the pixmap format information that is returned at the time of a connection setup. It contains:</p>
<pre>typedef struct {
        int depth;
        int bits_per_pixel;
        int scanline_pad;
} XPixmapFormatValues;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-allplanes/">AllPlanes</a></b>(3), <b><a href="/docs/linux/man/3-blackpixelofscreen/">BlackPixelOfScreen</a></b>(3), <b><a href="/docs/linux/man/3-iscursorkey/">IsCursorKey</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
