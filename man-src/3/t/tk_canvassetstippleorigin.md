---
title: "tk_canvassetstippleorigin(3)"
name: "tk_canvassetstippleorigin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_canvassetstippleorigin/"
description: "Tk_CanvasTkwin, Tk_CanvasGetCoord, Tk_CanvasDrawableCoords, Tk_CanvasSetStippleOrigin, Tk_CanvasWindowCoords, Tk_CanvasEventuallyRedraw, Tk_CanvasTagsOption – utility procedures for canvas type managers"
---

<p>Tk_CanvasTkwin, Tk_CanvasGetCoord, Tk_CanvasDrawableCoords, Tk_CanvasSetStippleOrigin, Tk_CanvasWindowCoords, Tk_CanvasEventuallyRedraw, Tk_CanvasTagsOption – utility procedures for canvas type managers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_Window
Tk_CanvasTkwin(canvas)
int
Tk_CanvasGetCoord(interp, canvas, string, doublePtr)
Tk_CanvasDrawableCoords(canvas, x, y, drawableXPtr, drawableYPtr)
Tk_CanvasSetStippleOrigin(canvas, gc)
Tk_CanvasWindowCoords(canvas, x, y, screenXPtr, screenYPtr)
Tk_CanvasEventuallyRedraw(canvas, x1, y1, x2, y2)
Tk_OptionParseProc *Tk_CanvasTagsParseProc;
Tk_OptionPrintProc *Tk_CanvasTagsPrintProc;</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Canvas <i>canvas</i> (in)</dt> 
<dd>A token that identifies a canvas widget.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>Textual description of a canvas coordinate.</dd> 
<dt>double <i>*doublePtr</i> (out)</dt> 
<dd>Points to place to store a converted coordinate.</dd> 
<dt>double <i>x</i> (in)</dt> 
<dd>An x coordinate in the space of the canvas.</dd> 
<dt>double <i>y</i> (in)</dt> 
<dd>A y coordinate in the space of the canvas.</dd> 
<dt>short <i>*drawableXPtr</i> (out)</dt> 
<dd>Pointer to a location in which to store an x coordinate in the space of the drawable currently being used to redisplay the canvas.</dd> 
<dt>short <i>*drawableYPtr</i> (out)</dt> 
<dd>Pointer to a location in which to store a y coordinate in the space of the drawable currently being used to redisplay the canvas.</dd> 
<dt>GC <i>gc</i> (out)</dt> 
<dd>Graphics context to modify.</dd> 
<dt>short <i>*screenXPtr</i> (out)</dt> 
<dd>Points to a location in which to store the screen coordinate in the canvas window that corresponds to <i>x</i>.</dd> 
<dt>short <i>*screenYPtr</i> (out)</dt> 
<dd>Points to a location in which to store the screen coordinate in the canvas window that corresponds to <i>y</i>.</dd> 
<dt>int <i>x1</i> (in)</dt> 
<dd>Left edge of the region that needs redisplay. Only pixels at or to the right of this coordinate need to be redisplayed.</dd> 
<dt>int <i>y1</i> (in)</dt> 
<dd>Top edge of the region that needs redisplay. Only pixels at or below this coordinate need to be redisplayed.</dd> 
<dt>int <i>x2</i> (in)</dt> 
<dd>Right edge of the region that needs redisplay. Only pixels to the left of this coordinate need to be redisplayed.</dd> 
<dt>int <i>y2</i> (in)</dt> 
<dd>Bottom edge of the region that needs redisplay. Only pixels above this coordinate need to be redisplayed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are called by canvas type managers to perform various utility functions.</p>
<p><b>Tk_CanvasTkwin</b> returns the Tk_Window associated with a particular canvas.</p>
<p><b>Tk_CanvasGetCoord</b> translates a string specification of a coordinate (such as <b>2p</b> or <b>1.6c</b>) into a double-precision canvas coordinate. If <i>string</i> is a valid coordinate description then <b>Tk_CanvasGetCoord</b> stores the corresponding canvas coordinate at *<i>doublePtr</i> and returns <b>TCL_OK</b>. Otherwise it stores an error message in the interpreter result and returns <b>TCL_ERROR</b>.</p>
<p><b>Tk_CanvasDrawableCoords</b> is called by type managers during redisplay to compute where to draw things. Given <i>x</i> and <i>y</i> coordinates in the space of the canvas, <b>Tk_CanvasDrawableCoords</b> computes the corresponding pixel in the drawable that is currently being used for redisplay; it returns those coordinates in *<i>drawableXPtr</i> and *<i>drawableYPtr</i>. This procedure should not be invoked except during redisplay.</p>
<p><b>Tk_CanvasSetStippleOrigin</b> is also used during redisplay. It sets the stipple origin in <i>gc</i> so that stipples drawn with <i>gc</i> in the current offscreen pixmap will line up with stipples drawn with origin (0,0) in the canvas's actual window. <b>Tk_CanvasSetStippleOrigin</b> is needed in order to guarantee that stipple patterns line up properly when the canvas is redisplayed in small pieces. Redisplays are carried out in double-buffered fashion where a piece of the canvas is redrawn in an offscreen pixmap and then copied back onto the screen. In this approach the stipple origins in graphics contexts need to be adjusted during each redisplay to compensate for the position of the off-screen pixmap relative to the window. If an item is being drawn with stipples, its type manager typically calls <b>Tk_CanvasSetStippleOrigin</b> just before using <i>gc</i> to draw something; after it is finished drawing, the type manager calls <b>XSetTSOrigin</b> to restore the origin in <i>gc</i> back to (0,0) (the restore is needed because graphics contexts are shared, so they cannot be modified permanently).</p>
<p><b>Tk_CanvasWindowCoords</b> is similar to <b>Tk_CanvasDrawableCoords</b> except that it returns coordinates in the canvas's window on the screen, instead of coordinates in an off-screen pixmap.</p>
<p><b>Tk_CanvasEventuallyRedraw</b> may be invoked by a type manager to inform Tk that a portion of a canvas needs to be redrawn. The <i>x1</i>, <i>y1</i>, <i>x2</i>, and <i>y2</i> arguments specify the region that needs to be redrawn, in canvas coordinates. Type managers rarely need to invoke <b>Tk_CanvasEventuallyRedraw</b>, since Tk can normally figure out when an item has changed and make the redisplay request on its behalf (this happens, for example whenever Tk calls a <i>configureProc</i> or <i>scaleProc</i>). The only time that a type manager needs to call <b>Tk_CanvasEventuallyRedraw</b> is if an item has changed on its own without being invoked through one of the procedures in its Tk_ItemType; this could happen, for example, in an image item if the image is modified using image commands.</p>
<p><b>Tk_CanvasTagsParseProc</b> and <b>Tk_CanvasTagsPrintProc</b> are procedures that handle the <b>-tags</b> option for canvas items. The code of a canvas type manager will not call these procedures directly, but will use their addresses to create a <b>Tk_CustomOption</b> structure for the <b>-tags</b> option. The code typically looks like this:</p>
 <pre>static const Tk_CustomOption tagsOption = {Tk_CanvasTagsParseProc,
    Tk_CanvasTagsPrintProc, NULL
};
static const Tk_ConfigSpec configSpecs[] = {
    ...
    {TK_CONFIG_CUSTOM, &quot;-tags&quot;, NULL, NULL,
        NULL, 0, TK_CONFIG_NULL_OK, &amp;tagsOption},
    ...
};</pre> <h2>KEYWORDS</h2>
<p>canvas, focus, item type, redisplay, selection, type manager</p>
