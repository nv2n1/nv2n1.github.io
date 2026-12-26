---
title: "tk_getvisual(3)"
name: "tk_getvisual"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getvisual/"
description: "Tk_GetVisual – translate from string to visual"
---

<p>Tk_GetVisual – translate from string to visual</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Visual *
Tk_GetVisual(interp, tkwin, string, depthPtr, colormapPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window in which the visual will be used.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>String that identifies the desired visual. See below for valid formats.</dd> 
<dt>int <i>*depthPtr</i> (out)</dt> 
<dd>Depth of returned visual gets stored here.</dd> 
<dt>Colormap <i>*colormapPtr</i> (out)</dt> 
<dd>If non-NULL then a suitable colormap for visual is found and its identifier is stored here.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetVisual</b> takes a string description of a visual and finds a suitable X Visual for use in <i>tkwin</i>, if there is one. It returns a pointer to the X Visual structure for the visual and stores the number of bits per pixel for it at <i>*depthPtr</i>. If <i>string</i> is unrecognizable or if no suitable visual could be found, then NULL is returned and <b>Tk_GetVisual</b> leaves an error message in interpreter <i>interp</i>'s result. If <i>colormap</i> is non-NULL then <b>Tk_GetVisual</b> also locates an appropriate colormap for use with the result visual and stores its X identifier at <i>*colormapPtr</i>.</p>
<p>The <i>string</i> argument specifies the desired visual in one of the following ways:</p>
<dl> 
<dt><i>class depth</i></dt> 
<dd>The string consists of a class name followed by an integer depth, with any amount of white space (including none) in between. <i>class</i> selects what sort of visual is desired and must be one of <b>directcolor</b>, <b>grayscale</b>, <b>greyscale</b>, <b>pseudocolor</b>, <b>staticcolor</b>, <b>staticgray</b>, <b>staticgrey</b>, or <b>truecolor</b>, or a unique abbreviation. <i>depth</i> specifies how many bits per pixel are needed for the visual. If possible, <b>Tk_GetVisual</b> will return a visual with this depth; if there is no visual of the desired depth then <b>Tk_GetVisual</b> looks first for a visual with greater depth, then one with less depth.</dd> 
<dt><b>default</b></dt> 
<dd>Use the default visual for <i>tkwin</i>'s screen.</dd> 
<dt><i>pathName</i></dt> 
<dd>Use the visual for the window given by <i>pathName</i>. <i>pathName</i> must be the name of a window on the same screen as <i>tkwin</i>.</dd> 
<dt><i>number</i></dt> 
<dd>Use the visual whose X identifier is <i>number</i>.</dd> 
<dt><b>best</b> ?<i>depth</i>?</dt> 
<dd>Choose the “best possible” visual, using the following rules, in decreasing order of priority:</dd>
</dl> <dl> 
<dt>(a)</dt> 
<dd>a visual that has exactly the desired depth is best, followed by a visual with greater depth than requested (but as little extra as possible), followed by a visual with less depth than requested (but as great a depth as possible);</dd> 
<dt>(b)</dt> 
<dd>if no <i>depth</i> is specified, then the deepest available visual is chosen;</dd> 
<dt>(c)</dt> 
<dd><b>pseudocolor</b> is better than <b>truecolor</b> or <b>directcolor</b>, which are better than <b>staticcolor</b>, which is better than <b>staticgray</b> or <b>grayscale</b>;</dd> 
<dt>(d)</dt> 
<dd>the default visual for the screen is better than any other visual.</dd>
</dl> <h2>CREDITS</h2>
<p>The idea for <b>Tk_GetVisual</b>, and the first implementation, came from Paul Mackerras.</p> <h2>KEYWORDS</h2>
<p>colormap, screen, visual</p>
