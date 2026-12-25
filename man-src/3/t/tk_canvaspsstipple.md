---
title: "tk_canvaspsstipple(3)"
name: "tk_canvaspsstipple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_canvaspsstipple/"
description: "Tk_CanvasPsY, Tk_CanvasPsBitmap, Tk_CanvasPsColor, Tk_CanvasPsFont, Tk_CanvasPsPath, Tk_CanvasPsStipple – utility procedures for generating Postscript for canvases"
---

<p>Tk_CanvasPsY, Tk_CanvasPsBitmap, Tk_CanvasPsColor, Tk_CanvasPsFont, Tk_CanvasPsPath, Tk_CanvasPsStipple – utility procedures for generating Postscript for canvases</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
double
Tk_CanvasPsY(canvas, canvasY)
int
Tk_CanvasPsBitmap(interp, canvas, bitmap, x, y, width, height)
int
Tk_CanvasPsColor(interp, canvas, colorPtr)
int
Tk_CanvasPsFont(interp, canvas, tkFont)
Tk_CanvasPsPath(interp, canvas, coordPtr, numPoints)
int
Tk_CanvasPsStipple(interp, canvas, bitmap)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Canvas <i>canvas</i> (in)</dt> 
<dd>A token that identifies a canvas widget for which Postscript is being generated.</dd> 
<dt>double <i>canvasY</i> (in)</dt> 
<dd>Y-coordinate in the space of the canvas.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>A Tcl interpreter; Postscript is appended to its result, or the result may be replaced with an error message.</dd> 
<dt>Pixmap <i>bitmap</i> (in)</dt> 
<dd>Bitmap to use for generating Postscript.</dd> 
<dt>int <i>x</i> (in)</dt> 
<dd>X-coordinate within <i>bitmap</i> of left edge of region to output.</dd> 
<dt>int <i>y</i> (in)</dt> 
<dd>Y-coordinate within <i>bitmap</i> of top edge of region to output.</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>Width of region of bitmap to output, in pixels.</dd> 
<dt>int <i>height</i> (in)</dt> 
<dd>Height of region of bitmap to output, in pixels.</dd> 
<dt>XColor <i>*colorPtr</i> (in)</dt> 
<dd>Information about color value to set in Postscript.</dd> 
<dt>Tk_Font <i>tkFont</i> (in)</dt> 
<dd>Font for which Postscript is to be generated.</dd> 
<dt>double <i>*coordPtr</i> (in)</dt> 
<dd>Pointer to an array of coordinates for one or more points specified in canvas coordinates. The order of values in <i>coordPtr</i> is x1, y1, x2, y2, x3, y3, and so on.</dd> 
<dt>int <i>numPoints</i> (in)</dt> 
<dd>Number of points at <i>coordPtr</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are called by canvas type managers to carry out common functions related to generating Postscript. Most of the procedures take a <i>canvas</i> argument, which refers to a canvas widget for which Postscript is being generated.</p>
<p><b>Tk_CanvasPsY</b> takes as argument a y-coordinate in the space of a canvas and returns the value that should be used for that point in the Postscript currently being generated for <i>canvas</i>. Y coordinates require transformation because Postscript uses an origin at the lower-left corner whereas X uses an origin at the upper-left corner. Canvas x coordinates can be used directly in Postscript without transformation.</p>
<p><b>Tk_CanvasPsBitmap</b> generates Postscript to describe a region of a bitmap. The Postscript is generated in proper image data format for Postscript, i.e., as data between angle brackets, one bit per pixel. The Postscript is appended to the result of interpreter <i>interp</i> and <b>TCL_OK</b> is returned unless an error occurs, in which case <b>TCL_ERROR</b> is returned and the interpreter result is overwritten with an error message.</p>
<p><b>Tk_CanvasPsColor</b> generates Postscript to set the current color to correspond to its <i>colorPtr</i> argument, taking into account any color map specified in the <b>postscript</b> command. It appends the Postscript to the interpreter <i>interp</i>'s result and returns <b>TCL_OK</b> unless an error occurs, in which case <b>TCL_ERROR</b> is returned and the interpreter's result is overwritten with an error message.</p>
<p><b>Tk_CanvasPsFont</b> generates Postscript that sets the current font to match <i>tkFont</i> as closely as possible. <b>Tk_CanvasPsFont</b> takes into account any font map specified in the <b>postscript</b> command, and it does the best it can at mapping X fonts to Postscript fonts. It appends the Postscript to interpreter <i>interp</i>'s result and returns <b>TCL_OK</b> unless an error occurs, in which case <b>TCL_ERROR</b> is returned and the interpreter's result is overwritten with an error message.</p>
<p><b>Tk_CanvasPsPath</b> generates Postscript to set the current path to the set of points given by <i>coordPtr</i> and <i>numPoints</i>. It appends the resulting Postscript to the result of interpreter <i>interp</i>.</p>
<p><b>Tk_CanvasPsStipple</b> generates Postscript that will fill the current path in stippled fashion. It uses <i>bitmap</i> as the stipple pattern and the current Postscript color; ones in the stipple bitmap are drawn in the current color, and zeroes are not drawn at all. The Postscript is appended to interpreter <i>interp</i>'s result and <b>TCL_OK</b> is returned, unless an error occurs, in which case <b>TCL_ERROR</b> is returned and the interpreter's result is overwritten with an error message.</p> <h2>KEYWORDS</h2>
<p>bitmap, canvas, color, font, path, Postscript, stipple</p>
