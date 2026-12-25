---
title: "tk_drawfocushighlight(3)"
name: "tk_drawfocushighlight"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_drawfocushighlight/"
description: "Tk_DrawFocusHighlight – draw the traversal highlight ring for a widget"
---

<p>Tk_DrawFocusHighlight – draw the traversal highlight ring for a widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_DrawFocusHighlight(tkwin, gc, width, drawable)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Window for which the highlight is being drawn. Used to retrieve the window's dimensions, among other things.</dd> 
<dt>GC <i>gc</i> (in)</dt> 
<dd>Graphics context to use for drawing the highlight.</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>Width of the highlight ring, in pixels.</dd> 
<dt>Drawable <i>drawable</i> (in)</dt> 
<dd>Drawable in which to draw the highlight; usually an offscreen pixmap for double buffering.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_DrawFocusHighlight</b> is a utility procedure that draws the traversal highlight ring for a widget. It is typically invoked by widgets during redisplay.</p> <h2>KEYWORDS</h2>
<p>focus, traversal highlight</p>
