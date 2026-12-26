---
title: "xdrawsegments(3)"
name: "xdrawsegments"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdrawsegments/"
description: "XDrawLine, XDrawLines, XDrawSegments, XSegment – draw lines, polygons, and line structure"
---

<p>XDrawLine, XDrawLines, XDrawSegments, XSegment – draw lines, polygons, and line structure</p> <h2>SYNTAX</h2>
<p>int XDrawLine(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x1</i>, int <i>y1</i>, int <i>x2</i>, int <i>y2</i>);</p>
<p>int XDrawLines(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, XPoint *<i>points</i>, int <i>npoints</i>, int <i>mode</i>);</p>
<p>int XDrawSegments(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, XSegment *<i>segments</i>, int <i>nsegments</i>);</p> <h2>ARGUMENTS</h2>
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
<dt><i>nsegments</i></dt> 
<dd>Specifies the number of segments in the array.</dd> 
<dt><i>points</i></dt> 
<dd>Specifies an array of points.</dd> 
<dt><i>segments</i></dt> 
<dd>Specifies an array of segments.</dd> 
<dt><i>x1</i></dt> 
<dd></dd> 
<dt><i>y1</i></dt> 
<dd></dd> 
<dt><i>x2</i></dt> 
<dd></dd> 
<dt><i>y2</i></dt> 
<dd>Specify the points (x1, y1) and (x2, y2) to be connected.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XDrawLine</b> function uses the components of the specified GC to draw a line between the specified set of points (x1, y1) and (x2, y2). It does not perform joining at coincident endpoints. For any given line, <b>XDrawLine</b> does not draw a pixel more than once. If lines intersect, the intersecting pixels are drawn multiple times.</p>
<p>The <b>XDrawLines</b> function uses the components of the specified GC to draw npoints-1 lines between each pair of points (point[i], point[i+1]) in the array of <b>XPoint</b> structures. It draws the lines in the order listed in the array. The lines join correctly at all intermediate points, and if the first and last points coincide, the first and last lines also join correctly. For any given line, <b>XDrawLines</b> does not draw a pixel more than once. If thin (zero line-width) lines intersect, the intersecting pixels are drawn multiple times. If wide lines intersect, the intersecting pixels are drawn only once, as though the entire <b>PolyLine</b> protocol request were a single, filled shape. <b>CoordModeOrigin</b> treats all coordinates as relative to the origin, and <b>CoordModePrevious</b> treats all coordinates after the first as relative to the previous point.</p>
<p>The <b>XDrawSegments</b> function draws multiple, unconnected lines. For each segment, <b>XDrawSegments</b> draws a line between (x1, y1) and (x2, y2). It draws the lines in the order listed in the array of <b>XSegment</b> structures and does not perform joining at coincident endpoints. For any given line, <b>XDrawSegments</b> does not draw a pixel more than once. If lines intersect, the intersecting pixels are drawn multiple times.</p>
<p>All three functions use these GC components: function, plane-mask, line-width, line-style, cap-style, fill-style, subwindow-mode, clip-x-origin, clip-y-origin, and clip-mask. The <b>XDrawLines</b> function also uses the join-style GC component. All three functions also use these GC mode-dependent components: foreground, background, tile, stipple, tile-stipple-x-origin, tile-stipple-y-origin, dash-offset, and dash-list.</p>
<p><b>XDrawLine</b>, <b>XDrawLines</b>, and <b>XDrawSegments</b> can generate <b>BadDrawable</b>, <b>BadGC</b>, and <b>BadMatch</b> errors. <b>XDrawLines</b> can also generate a <b>BadValue</b> error.</p> <h2>STRUCTURES</h2>
<p>The <b>XSegment</b> structure contains:</p>

<pre>typedef struct {
        short x1, y1, x2, y2;
} XSegment;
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
<p><b><a href="/docs/linux/man/3-xdrawarc/">XDrawArc</a></b>(3), <b><a href="/docs/linux/man/3-xdrawpoint/">XDrawPoint</a></b>(3), <b><a href="/docs/linux/man/3-xdrawrectangle/">XDrawRectangle</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
