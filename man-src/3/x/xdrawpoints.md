---
title: "xdrawpoints(3)"
name: "xdrawpoints"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdrawpoints/"
description: "XDrawPoint, XDrawPoints, XPoint – draw points and points structure"
---

<p>XDrawPoint, XDrawPoints, XPoint – draw points and points structure</p> <h2>SYNTAX</h2>
<p>int XDrawPoint(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>);</p>
<p>int XDrawPoints(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, XPoint *<i>points</i>, int <i>npoints</i>, int <i>mode</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>d</i></dt> 
<dd>Specifies the drawable.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the coordinate mode. You can pass <b>CoordModeOrigin</b> or <b>CoordModePrevious</b>.</dd> 
<dt><i>npoints</i></dt> 
<dd>Specifies the number of points in the array.</dd> 
<dt><i>points</i></dt> 
<dd>Specifies an array of points.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates where you want the point drawn.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XDrawPoint</b> function uses the foreground pixel and function components of the GC to draw a single point into the specified drawable; <b>XDrawPoints</b> draws multiple points this way. <b>CoordModeOrigin</b> treats all coordinates as relative to the origin, and <b>CoordModePrevious</b> treats all coordinates after the first as relative to the previous point. <b>XDrawPoints</b> draws the points in the order listed in the array.</p>
<p>Both functions use these GC components: function, plane-mask, foreground, subwindow-mode, clip-x-origin, clip-y-origin, and clip-mask.</p>
<p><b>XDrawPoint</b> can generate <b>BadDrawable</b>, <b>BadGC</b>, and <b>BadMatch</b> errors. <b>XDrawPoints</b> can generate <b>BadDrawable</b>, <b>BadGC</b>, <b>BadMatch</b>, and <b>BadValue</b> errors.</p> <h2>STRUCTURES</h2>
<p>The <b>XPoint</b> structure contains:</p>

<pre>typedef struct {
        short x, y;
} XPoint;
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
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdrawarc/">XDrawArc</a></b>(3), <b><a href="/docs/linux/man/3-xdrawline/">XDrawLine</a></b>(3), <b><a href="/docs/linux/man/3-xdrawrectangle/">XDrawRectangle</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
