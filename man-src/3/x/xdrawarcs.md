---
title: "xdrawarcs(3)"
name: "xdrawarcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdrawarcs/"
description: "XDrawArc, XDrawArcs, XArc – draw arcs and arc structure"
---

<p>XDrawArc, XDrawArcs, XArc – draw arcs and arc structure</p> <h2>SYNTAX</h2>
<p>int XDrawArc(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, unsigned int <i>width</i>, unsigned int <i>height</i>, int <i>angle1</i>, int <i>angle2</i>);</p>
<p>int XDrawArcs(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, XArc *<i>arcs</i>, int <i>narcs</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>angle1</i></dt> 
<dd>Specifies the start of the arc relative to the three-o'clock position from the center, in units of degrees * 64.</dd> 
<dt><i>angle2</i></dt> 
<dd>Specifies the path and extent of the arc relative to the start of the arc, in units of degrees * 64.</dd> 
<dt><i>arcs</i></dt> 
<dd>Specifies an array of arcs.</dd> 
<dt><i>d</i></dt> 
<dd>Specifies the drawable.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>narcs</i></dt> 
<dd>Specifies the number of arcs in the array.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height, which are the major and minor axes of the arc.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which are relative to the origin of the drawable and specify the upper-left corner of the bounding rectangle.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XDrawArc</b> draws a single circular or elliptical arc, and <b>XDrawArcs</b> draws multiple circular or elliptical arcs. Each arc is specified by a rectangle and two angles. The center of the circle or ellipse is the center of the rectangle, and the major and minor axes are specified by the width and height. Positive angles indicate counterclockwise motion, and negative angles indicate clockwise motion. If the magnitude of angle2 is greater than 360 degrees, <b>XDrawArc</b> or <b>XDrawArcs</b> truncates it to 360 degrees.</p>
<p>For an arc specified as <math> <mrow><mo>[</mo><mi>x</mi><mo>,</mo><mi>y</mi><mo>,</mo><mi fontstyle="italic">width</mi><mo>,</mo><mi fontstyle="italic">height</mi><mo>,</mo><mi fontstyle="italic">angle</mi><mn>1</mn><mo>,</mo><mi fontstyle="italic">angle</mi><mn>2</mn><mo>]</mo></mrow> </math> , the origin of the major and minor axes is at <math> <mrow><mo>[</mo><mi>x</mi><mo>+</mo><mrow><mfrac><mi fontstyle="italic">width</mi><mn>2</mn></mfrac></mrow><mo>,</mo><mi>y</mi><mo>+</mo><mrow><mfrac><mi fontstyle="italic">height</mi><mn>2</mn></mfrac></mrow><mo>]</mo></mrow> </math> , and the infinitely thin path describing the entire circle or ellipse intersects the horizontal axis at <math> <mrow><mo>[</mo><mi>x</mi><mo>,</mo><mi>y</mi><mo>+</mo><mrow><mfrac><mi fontstyle="italic">height</mi><mn>2</mn></mfrac></mrow><mo>]</mo></mrow> </math> and <math> <mrow><mo>[</mo><mi>x</mi><mo>+</mo><mi fontstyle="italic">width</mi><mo>,</mo><mi>y</mi><mo>+</mo><mrow><mfrac><mi fontstyle="italic">height</mi><mn>2</mn></mfrac></mrow><mo>]</mo></mrow> </math> and intersects the vertical axis at <math> <mrow><mo>[</mo><mi>x</mi><mo>+</mo><mrow><mfrac><mi fontstyle="italic">width</mi><mn>2</mn></mfrac></mrow><mo>,</mo><mi>y</mi><mo>]</mo></mrow> </math> and <math> <mrow><mo>[</mo><mi>x</mi><mo>+</mo><mrow><mfrac><mi fontstyle="italic">width</mi><mn>2</mn></mfrac></mrow><mo>,</mo><mi>y</mi><mo>+</mo><mi fontstyle="italic">height</mi><mo>]</mo></mrow> </math> . These coordinates can be fractional and so are not truncated to discrete coordinates. The path should be defined by the ideal mathematical path. For a wide line with line-width lw, the bounding outlines for filling are given by the two infinitely thin paths consisting of all points whose perpendicular distance from the path of the circle/ellipse is equal to lw/2 (which may be a fractional value). The cap-style and join-style are applied the same as for a line corresponding to the tangent of the circle/ellipse at the endpoint.</p>
<p>For an arc specified as <math> <mrow><mo>[</mo><mi>x</mi><mo>,</mo><mi>y</mi><mo>,</mo><mi fontstyle="italic">width</mi><mo>,</mo><mi fontstyle="italic">height</mi><mo>,</mo><mi fontstyle="italic">angle</mi><mn>1</mn><mo>,</mo><mi fontstyle="italic">angle</mi><mn>2</mn><mo>]</mo></mrow> </math> , the angles must be specified in the effectively skewed coordinate system of the ellipse (for a circle, the angles and coordinate systems are identical). The relationship between these angles and angles expressed in the normal coordinate system of the screen (as measured with a protractor) is as follows:</p>

<pre><math>
<mrow><mrow><mi>skewed-angle</mi></mrow><mo>=</mo><mi>atan</mi><mfenced open="(" close=")"><mrow><mi>tan</mi><mo>(</mo><mrow><mi>normal-angle</mi></mrow><mo>)</mo><mo>*</mo><mfrac><mi fontstyle="italic">width</mi><mi fontstyle="italic">height</mi></mfrac></mrow></mfenced><mo>+</mo><mi fontstyle="italic">adjust</mi></mrow>
</math>
</pre>
<p>The skewed-angle and normal-angle are expressed in radians (rather than in degrees scaled by 64) in the range <math> <mrow><mo>[</mo><mn>0</mn><mo>,</mo><mn>2</mn><mo>π</mo><mo>]</mo></mrow> </math> and where atan returns a value in the range <math> <mrow><mo>[</mo><mo>−</mo><mfrac><mo>π</mo><mn>2</mn></mfrac><mo>,</mo><mfrac><mo>π</mo><mn>2</mn></mfrac><mo>]</mo></mrow> </math> and adjust is:</p>

<table> <tr> <td>%0%</td> <td>for normal-angle in the range % [ 0 , ~pi over 2 ]%</td> </tr> <tr> <td>%pi%</td> <td>for normal-angle in the range % [ pi over 2 , ~{3 pi} over 2 ]%</td> </tr> <tr> <td>%2 pi%</td> <td>for normal-angle in the range % [ {3 pi} over 2 , ~2 pi ]%</td> </tr>
</table>
<p>For any given arc, <b>XDrawArc</b> and <b>XDrawArcs</b> do not draw a pixel more than once. If two arcs join correctly and if the line-width is greater than zero and the arcs intersect, <b>XDrawArc</b> and <b>XDrawArcs</b> do not draw a pixel more than once. Otherwise, the intersecting pixels of intersecting arcs are drawn multiple times. Specifying an arc with one endpoint and a clockwise extent draws the same pixels as specifying the other endpoint and an equivalent counterclockwise extent, except as it affects joins.</p>
<p>If the last point in one arc coincides with the first point in the following arc, the two arcs will join correctly. If the first point in the first arc coincides with the last point in the last arc, the two arcs will join correctly. By specifying one axis to be zero, a horizontal or vertical line can be drawn. Angles are computed based solely on the coordinate system and ignore the aspect ratio.</p>
<p>Both functions use these GC components: function, plane-mask, line-width, line-style, cap-style, join-style, fill-style, subwindow-mode, clip-x-origin, clip-y-origin, and clip-mask. They also use these GC mode-dependent components: foreground, background, tile, stipple, tile-stipple-x-origin, tile-stipple-y-origin, dash-offset, and dash-list.</p>
<p><b>XDrawArc</b> and <b>XDrawArcs</b> can generate <b>BadDrawable</b>, <b>BadGC</b>, and <b>BadMatch</b> errors.</p> <h2>STRUCTURES</h2>
<p>The <b>XArc</b> structure contains:</p>

<pre>typedef struct {
	short x, y;
	unsigned short width, height;
	short angle1, angle2;             /* Degrees * 64 */
} XArc;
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
<p><b><a href="/docs/linux/man/3-xdrawline/">XDrawLine</a></b>(3), <b><a href="/docs/linux/man/3-xdrawpoint/">XDrawPoint</a></b>(3), <b><a href="/docs/linux/man/3-xdrawrectangle/">XDrawRectangle</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
