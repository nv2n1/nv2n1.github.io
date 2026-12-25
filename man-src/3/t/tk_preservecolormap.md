---
title: "tk_preservecolormap(3)"
name: "tk_preservecolormap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_preservecolormap/"
description: "Tk_GetColormap, Tk_PreserveColormap, Tk_FreeColormap – allocate and free colormaps"
---

<p>Tk_GetColormap, Tk_PreserveColormap, Tk_FreeColormap – allocate and free colormaps</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Colormap
Tk_GetColormap(interp, tkwin, string)
Tk_PreserveColormap(display, colormap)
Tk_FreeColormap(display, colormap)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window in which colormap will be used.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>Selects a colormap: either <b>new</b> or the name of a window with the same screen and visual as <i>tkwin</i>.</dd> 
<dt>Display <i>*display</i> (in)</dt> 
<dd>Display for which <i>colormap</i> was allocated.</dd> 
<dt>Colormap <i>colormap</i> (in)</dt> 
<dd>Colormap to free or preserve; must have been returned by a previous call to <b>Tk_GetColormap</b> or <b>Tk_GetVisual</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are used to manage colormaps. <b>Tk_GetColormap</b> returns a colormap suitable for use in <i>tkwin</i>. If its <i>string</i> argument is <b>new</b> then a new colormap is created; otherwise <i>string</i> must be the name of another window with the same screen and visual as <i>tkwin</i>, and the colormap from that window is returned. If <i>string</i> does not make sense, or if it refers to a window on a different screen from <i>tkwin</i> or with a different visual than <i>tkwin</i>, then <b>Tk_GetColormap</b> returns <b>None</b> and leaves an error message in <i>interp</i>'s result.</p>
<p><b>Tk_PreserveColormap</b> increases the internal reference count for a colormap previously returned by <b>Tk_GetColormap</b>, which allows the colormap to be stored in several locations without knowing which order they will be released.</p>
<p><b>Tk_FreeColormap</b> should be called when a colormap returned by <b>Tk_GetColormap</b> is no longer needed. Tk maintains a reference count for each colormap returned by <b>Tk_GetColormap</b>, so there should eventually be one call to <b>Tk_FreeColormap</b> for each call to <b>Tk_GetColormap</b> and each call to <b>Tk_PreserveColormap</b>. When a colormap's reference count becomes zero, Tk releases the X colormap.</p>
<p><b>Tk_GetVisual</b> and <b>Tk_GetColormap</b> work together, in that a new colormap created by <b>Tk_GetVisual</b> may later be returned by <b>Tk_GetColormap</b>. The reference counting mechanism for colormaps includes both procedures, so callers of <b>Tk_GetVisual</b> must also call <b>Tk_FreeColormap</b> to release the colormap. If <b>Tk_GetColormap</b> is called with a <i>string</i> value of <b>new</b> then the resulting colormap will never be returned by <b>Tk_GetVisual</b>; however, it can be used in other windows by calling <b>Tk_GetColormap</b> with the original window's name as <i>string</i>.</p> <h2>KEYWORDS</h2>
<p>colormap, visual</p>
