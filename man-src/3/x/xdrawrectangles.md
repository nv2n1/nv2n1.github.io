---
title: "xdrawrectangles(3)"
name: "xdrawrectangles"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdrawrectangles/"
description: "XDrawRectangle, XDrawRectangles, XRectangle – draw rectangles and rectangles structure"
---

<p>XDrawRectangle, XDrawRectangles, XRectangle – draw rectangles and rectangles structure</p> <h2>SYNTAX</h2>
<p>int XDrawRectangle(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, unsigned int <i>width</i>, unsigned int <i>height</i>);</p>
<p>int XDrawRectangles(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, XRectangle <i>rectangles</i>[], int <i>nrectangles</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>d</i></dt> 
<dd>Specifies the drawable.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>nrectangles</i></dt> 
<dd>Specifies the number of rectangles in the array.</dd> 
<dt><i>rectangles</i></dt> 
<dd>Specifies an array of rectangles.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height, which specify the dimensions of the rectangle.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which specify the upper-left corner of the rectangle.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XDrawRectangle</b> and <b>XDrawRectangles</b> functions draw the outlines of the specified rectangle or rectangles as if a five-point <b>PolyLine</b> protocol request were specified for each rectangle:</p>
<dl> 
 
<dd>[x,y] [x+width,y] [x+width,y+height] [x,y+height] [x,y]</dd>
</dl>
<p>For the specified rectangle or rectangles, these functions do not draw a pixel more than once. <b>XDrawRectangles</b> draws the rectangles in the order listed in the array. If rectangles intersect, the intersecting pixels are drawn multiple times.</p>
<p>Both functions use these GC components: function, plane-mask, line-width, line-style, cap-style, join-style, fill-style, subwindow-mode, clip-x-origin, clip-y-origin, and clip-mask. They also use these GC mode-dependent components: foreground, background, tile, stipple, tile-stipple-x-origin, tile-stipple-y-origin, dash-offset, and dash-list.</p>
<p><b>XDrawRectangle</b> and <b>XDrawRectangles</b> can generate <b>BadDrawable</b>, <b>BadGC</b>, and <b>BadMatch</b> errors.</p> <h2>STRUCTURES</h2>
<p>The <b>XRectangle</b> structure contains:</p>

<pre>typedef struct {
        short x, y;
        unsigned short width, height;
} XRectangle;
</pre>
<p>All x and y members are signed integers. The width and height members are 16-bit unsigned integers. You should be careful not to generate coordinates and sizes out of the 16-bit ranges, because the protocol only has 16-bit fields for these values.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadDrawable</b></dt> 
<dd>A value for a Drawable argument does not name a defined Window or Pixmap.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window is used as a Drawable.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdrawarc/">XDrawArc</a></b>(3), <b><a href="/docs/linux/man/3-xdrawline/">XDrawLine</a></b>(3), <b><a href="/docs/linux/man/3-xdrawpoint/">XDrawPoint</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
