---
title: "tk_setbackgroundfromborder(3)"
name: "tk_setbackgroundfromborder"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_setbackgroundfromborder/"
description: "Tk_Alloc3DBorderFromObj, Tk_Get3DBorder, Tk_Get3DBorderFromObj, Tk_Draw3DRectangle, Tk_Fill3DRectangle, Tk_Draw3DPolygon, Tk_Fill3DPolygon, Tk_3DVerticalBevel, Tk_3DHorizontalBevel, Tk_SetBackgroundFromBorder, Tk_NameOf3DBorder, Tk_3DBorderColor, Tk_3DBorderGC, Tk_Free3DBorderFromObj, Tk_Free3DBorder – draw borders with three-dimensional appearance"
---

<p>Tk_Alloc3DBorderFromObj, Tk_Get3DBorder, Tk_Get3DBorderFromObj, Tk_Draw3DRectangle, Tk_Fill3DRectangle, Tk_Draw3DPolygon, Tk_Fill3DPolygon, Tk_3DVerticalBevel, Tk_3DHorizontalBevel, Tk_SetBackgroundFromBorder, Tk_NameOf3DBorder, Tk_3DBorderColor, Tk_3DBorderGC, Tk_Free3DBorderFromObj, Tk_Free3DBorder - draw borders with three-dimensional appearance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_3DBorder
Tk_Alloc3DBorderFromObj(interp, tkwin, objPtr)
Tk_3DBorder
Tk_Get3DBorder(interp, tkwin, colorName)
Tk_3DBorder
Tk_Get3DBorderFromObj(tkwin, objPtr)
Tk_Draw3DRectangle(tkwin, drawable, border, x, y, width, height, borderWidth, relief)
Tk_Fill3DRectangle(tkwin, drawable, border, x, y, width, height, borderWidth, relief)
Tk_Draw3DPolygon(tkwin, drawable, border, pointPtr, numPoints, polyBorderWidth, leftRelief)
Tk_Fill3DPolygon(tkwin, drawable, border, pointPtr, numPoints, polyBorderWidth, leftRelief)
Tk_3DVerticalBevel(tkwin, drawable, border, x, y, width, height, leftBevel, relief)
Tk_3DHorizontalBevel(tkwin, drawable, border, x, y, width, height, leftIn, rightIn, topBevel, relief)
Tk_SetBackgroundFromBorder(tkwin, border)
const char *
Tk_NameOf3DBorder(border)
XColor *
Tk_3DBorderColor(border)
GC *
Tk_3DBorderGC(tkwin, border, which)
Tk_Free3DBorderFromObj(tkwin, objPtr)
Tk_Free3DBorder(border)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window (for all procedures except <b>Tk_Get3DBorder</b>, must be the window for which the border was allocated).</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in)</dt> 
<dd>Pointer to value whose value describes color corresponding to background (flat areas). Illuminated edges will be brighter than this and shadowed edges will be darker than this.</dd> 
<dt>const char <i>*colorName</i> (in)</dt> 
<dd>Same as <i>objPtr</i> except value is supplied as a string rather than a value.</dd> 
<dt>Drawable <i>drawable</i> (in)</dt> 
<dd>X token for window or pixmap; indicates where graphics are to be drawn. Must either be the X window for <i>tkwin</i> or a pixmap with the same screen and depth as <i>tkwin</i>.</dd> 
<dt>Tk_3DBorder <i>border</i> (in)</dt> 
<dd>Token for border previously allocated in call to <b>Tk_Get3DBorder</b>.</dd> 
<dt>int <i>x</i> (in)</dt> 
<dd>X-coordinate of upper-left corner of rectangle describing border or bevel, in pixels.</dd> 
<dt>int <i>y</i> (in)</dt> 
<dd>Y-coordinate of upper-left corner of rectangle describing border or bevel, in pixels.</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>Width of rectangle describing border or bevel, in pixels.</dd> 
<dt>int <i>height</i> (in)</dt> 
<dd>Height of rectangle describing border or bevel, in pixels.</dd> 
<dt>int <i>borderWidth</i> (in)</dt> 
<dd>Width of border in pixels. Positive means border is inside rectangle given by <i>x</i>, <i>y</i>, <i>width</i>, <i>height</i>, negative means border is outside rectangle.</dd> 
<dt>int <i>relief</i> (in)</dt> 
<dd>Indicates 3-D position of interior of value relative to exterior; should be <b>TK_RELIEF_RAISED</b>, <b>TK_RELIEF_SUNKEN</b>, <b>TK_RELIEF_GROOVE</b>, <b>TK_RELIEF_SOLID</b>, or <b>TK_RELIEF_RIDGE</b> (may also be <b>TK_RELIEF_FLAT</b> for <b>Tk_Fill3DRectangle</b>).</dd> 
<dt>XPoint <i>*pointPtr</i> (in)</dt> 
<dd>Pointer to array of points describing the set of vertices in a polygon. The polygon need not be closed (it will be closed automatically if it is not).</dd> 
<dt>int <i>numPoints</i> (in)</dt> 
<dd>Number of points at <i>*pointPtr</i>.</dd> 
<dt>int <i>polyBorderWidth</i> (in)</dt> 
<dd>Width of border in pixels. If positive, border is drawn to left of trajectory given by <i>pointPtr</i>; if negative, border is drawn to right of trajectory. If <i>leftRelief</i> is <b>TK_RELIEF_GROOVE</b> or <b>TK_RELIEF_RIDGE</b> then the border is centered on the trajectory.</dd> 
<dt>int <i>leftRelief</i> (in)</dt> 
<dd>Height of left side of polygon's path relative to right. <b>TK_RELIEF_RAISED</b> means left side should appear higher and <b>TK_RELIEF_SUNKEN</b> means right side should appear higher; <b>TK_RELIEF_GROOVE</b> and <b>TK_RELIEF_RIDGE</b> mean the obvious things. For <b>Tk_Fill3DPolygon</b>, <b>TK_RELIEF_FLAT</b> may also be specified to indicate no difference in height.</dd> 
<dt>int <i>leftBevel</i> (in)</dt> 
<dd>Non-zero means this bevel forms the left side of the value; zero means it forms the right side.</dd> 
<dt>int <i>leftIn</i> (in)</dt> 
<dd>Non-zero means that the left edge of the horizontal bevel angles in, so that the bottom of the edge is farther to the right than the top. Zero means the edge angles out, so that the bottom is farther to the left than the top.</dd> 
<dt>int <i>rightIn</i> (in)</dt> 
<dd>Non-zero means that the right edge of the horizontal bevel angles in, so that the bottom of the edge is farther to the left than the top. Zero means the edge angles out, so that the bottom is farther to the right than the top.</dd> 
<dt>int <i>topBevel</i> (in)</dt> 
<dd>Non-zero means this bevel forms the top side of the value; zero means it forms the bottom side.</dd> 
<dt>int <i>which</i> (in)</dt> 
<dd>Specifies which of the border's graphics contexts is desired. Must be <b>TK_3D_FLAT_GC</b>, <b>TK_3D_LIGHT_GC</b>, or <b>TK_3D_DARK_GC</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures provide facilities for drawing window borders in a way that produces a three-dimensional appearance. <b>Tk_Alloc3DBorderFromObj</b> allocates colors and Pixmaps needed to draw a border in the window given by the <i>tkwin</i> argument. The value of <i>objPtr</i> is a standard Tk color name that determines the border colors. The color indicated by <i>objPtr</i> will not actually be used in the border; it indicates the background color for the window (i.e. a color for flat surfaces). The illuminated portions of the border will appear brighter than indicated by <i>objPtr</i>, and the shadowed portions of the border will appear darker than <i>objPtr</i>.</p>
<p><b>Tk_Alloc3DBorderFromObj</b> returns a token that may be used in later calls to <b>Tk_Draw3DRectangle</b>. If an error occurs in allocating information for the border (e.g. a bogus color name was given) then NULL is returned and an error message is left as the result of interpreter <i>interp</i>. If it returns successfully, <b>Tk_Alloc3DBorderFromObj</b> caches information about the return value in <i>objPtr</i>, which speeds up future calls to <b>Tk_Alloc3DBorderFromObj</b> with the same <i>objPtr</i> and <i>tkwin</i>.</p>
<p><b>Tk_Get3DBorder</b> is identical to <b>Tk_Alloc3DBorderFromObj</b> except that the color is specified with a string instead of a value. This prevents <b>Tk_Get3DBorder</b> from caching the return value, so <b>Tk_Get3DBorder</b> is less efficient than <b>Tk_Alloc3DBorderFromObj</b>.</p>
<p><b>Tk_Get3DBorderFromObj</b> returns the token for an existing border, given the window and color name used to create the border. <b>Tk_Get3DBorderFromObj</b> does not actually create the border; it must already have been created with a previous call to <b>Tk_Alloc3DBorderFromObj</b> or <b>Tk_Get3DBorder</b>. The return value is cached in <i>objPtr</i>, which speeds up future calls to <b>Tk_Get3DBorderFromObj</b> with the same <i>objPtr</i> and <i>tkwin</i>.</p>
<p>Once a border structure has been created, <b>Tk_Draw3DRectangle</b> may be invoked to draw the border. The <i>tkwin</i> argument specifies the window for which the border was allocated, and <i>drawable</i> specifies a window or pixmap in which the border is to be drawn. <i>Drawable</i> need not refer to the same window as <i>tkwin</i>, but it must refer to a compatible pixmap or window: one associated with the same screen and with the same depth as <i>tkwin</i>. The <i>x</i>, <i>y</i>, <i>width</i>, and <i>height</i> arguments define the bounding box of the border region within <i>drawable</i> (usually <i>x</i> and <i>y</i> are zero and <i>width</i> and <i>height</i> are the dimensions of the window), and <i>borderWidth</i> specifies the number of pixels actually occupied by the border. The <i>relief</i> argument indicates which of several three-dimensional effects is desired: <b>TK_RELIEF_RAISED</b> means that the interior of the rectangle should appear raised relative to the exterior of the rectangle, and <b>TK_RELIEF_SUNKEN</b> means that the interior should appear depressed. <b>TK_RELIEF_GROOVE</b> and <b>TK_RELIEF_RIDGE</b> mean that there should appear to be a groove or ridge around the exterior of the rectangle.</p>
<p><b>Tk_Fill3DRectangle</b> is somewhat like <b>Tk_Draw3DRectangle</b> except that it first fills the rectangular area with the background color (one corresponding to the color used to create <i>border</i>). Then it calls <b>Tk_Draw3DRectangle</b> to draw a border just inside the outer edge of the rectangular area. The argument <i>relief</i> indicates the desired effect (<b>TK_RELIEF_FLAT</b> means no border should be drawn; all that happens is to fill the rectangle with the background color).</p>
<p>The procedure <b>Tk_Draw3DPolygon</b> may be used to draw more complex shapes with a three-dimensional appearance. The <i>pointPtr</i> and <i>numPoints</i> arguments define a trajectory, <i>polyBorderWidth</i> indicates how wide the border should be (and on which side of the trajectory to draw it), and <i>leftRelief</i> indicates which side of the trajectory should appear raised. <b>Tk_Draw3DPolygon</b> draws a border around the given trajectory using the colors from <i>border</i> to produce a three-dimensional appearance. If the trajectory is non-self-intersecting, the appearance will be a raised or sunken polygon shape. The trajectory may be self-intersecting, although it's not clear how useful this is.</p>
<p><b>Tk_Fill3DPolygon</b> is to <b>Tk_Draw3DPolygon</b> what <b>Tk_Fill3DRectangle</b> is to <b>Tk_Draw3DRectangle</b>: it fills the polygonal area with the background color from <i>border</i>, then calls <b>Tk_Draw3DPolygon</b> to draw a border around the area (unless <i>leftRelief</i> is <b>TK_RELIEF_FLAT</b>; in this case no border is drawn).</p>
<p>The procedures <b>Tk_3DVerticalBevel</b> and <b>Tk_3DHorizontalBevel</b> provide lower-level drawing primitives that are used by procedures such as <b>Tk_Draw3DRectangle</b>. These procedures are also useful in their own right for drawing rectilinear border shapes. <b>Tk_3DVerticalBevel</b> draws a vertical beveled edge, such as the left or right side of a rectangle, and <b>Tk_3DHorizontalBevel</b> draws a horizontal beveled edge, such as the top or bottom of a rectangle. Each procedure takes <i>x</i>, <i>y</i>, <i>width</i>, and <i>height</i> arguments that describe the rectangular area of the beveled edge (e.g., <i>width</i> is the border width for <b>Tk_3DVerticalBevel</b>). The <i>leftBorder</i> and <i>topBorder</i> arguments indicate the position of the border relative to the “inside” of the value, and <i>relief</i> indicates the relief of the inside of the value relative to the outside. <b>Tk_3DVerticalBevel</b> just draws a rectangular region. <b>Tk_3DHorizontalBevel</b> draws a trapezoidal region to generate mitered corners; it should be called after <b>Tk_3DVerticalBevel</b> (otherwise <b>Tk_3DVerticalBevel</b> will overwrite the mitering in the corner). The <i>leftIn</i> and <i>rightIn</i> arguments to <b>Tk_3DHorizontalBevel</b> describe the mitering at the corners; a value of 1 means that the bottom edge of the trapezoid will be shorter than the top, 0 means it will be longer. For example, to draw a rectangular border the top bevel should be drawn with 1 for both <i>leftIn</i> and <i>rightIn</i>, and the bottom bevel should be drawn with 0 for both arguments.</p>
<p>The procedure <b>Tk_SetBackgroundFromBorder</b> will modify the background pixel and/or pixmap of <i>tkwin</i> to produce a result compatible with <i>border</i>. For color displays, the resulting background will just be the color specified when <i>border</i> was created; for monochrome displays, the resulting background will be a light stipple pattern, in order to distinguish the background from the illuminated portion of the border.</p>
<p>Given a token for a border, the procedure <b>Tk_NameOf3DBorder</b> will return the color name that was used to create the border.</p>
<p>The procedure <b>Tk_3DBorderColor</b> returns the XColor structure that will be used for flat surfaces drawn for its <i>border</i> argument by procedures like <b>Tk_Fill3DRectangle</b>. The return value corresponds to the color name that was used to create the border. The XColor, and its associated pixel value, will remain allocated as long as <i>border</i> exists.</p>
<p>The procedure <b>Tk_3DBorderGC</b> returns one of the X graphics contexts that are used to draw the border. The argument <i>which</i> selects which one of the three possible GC's: <b>TK_3D_FLAT_GC</b> returns the context used for flat surfaces, <b>TK_3D_LIGHT_GC</b> returns the context for light shadows, and <b>TK_3D_DARK_GC</b> returns the context for dark shadows.</p>
<p>When a border is no longer needed, <b>Tk_Free3DBorderFromObj</b> or <b>Tk_Free3DBorder</b> should be called to release the resources associated with it. For <b>Tk_Free3DBorderFromObj</b> the border to release is specified with the window and color name used to create the border; for <b>Tk_Free3DBorder</b> the border to release is specified with the Tk_3DBorder token for the border. There should be exactly one call to <b>Tk_Free3DBorderFromObj</b> or <b>Tk_Free3DBorder</b> for each call to <b>Tk_Alloc3DBorderFromObj</b> or <b>Tk_Get3DBorder</b>.</p> <h2>KEYWORDS</h2>
<p>3D, background, border, color, depressed, illumination, value, polygon, raised, shadow, three-dimensional effect</p>
