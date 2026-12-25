---
title: "tk_setwindowvisual(3)"
name: "tk_setwindowvisual"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_setwindowvisual/"
description: "Tk_SetWindowVisual – change visual characteristics of window"
---

<p>Tk_SetWindowVisual – change visual characteristics of window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_SetWindowVisual(tkwin, visual, depth, colormap)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd> 
<dt>Visual <i>*visual</i> (in)</dt> 
<dd>New visual type to use for <i>tkwin</i>.</dd> 
<dt>int <i>depth</i> (in)</dt> 
<dd>Number of bits per pixel desired for <i>tkwin</i>.</dd> 
<dt>Colormap <i>colormap</i> (in)</dt> 
<dd>New colormap for <i>tkwin</i>, which must be compatible with <i>visual</i> and <i>depth</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When Tk creates a new window it assigns it the default visual characteristics (visual, depth, and colormap) for its screen. <b>Tk_SetWindowVisual</b> may be called to change them. <b>Tk_SetWindowVisual</b> must be called before the window has actually been created in X (e.g. before <b>Tk_MapWindow</b> or <b>Tk_MakeWindowExist</b> has been invoked for the window). The safest thing is to call <b>Tk_SetWindowVisual</b> immediately after calling <b>Tk_CreateWindow</b>. If <i>tkwin</i> has already been created before <b>Tk_SetWindowVisual</b> is called then it returns 0 and does not make any changes; otherwise it returns 1 to signify that the operation completed successfully.</p>
<p>Note: <b>Tk_SetWindowVisual</b> should not be called if you just want to change a window's colormap without changing its visual or depth; call <b>Tk_SetWindowColormap</b> instead.</p> <h2>KEYWORDS</h2>
<p>colormap, depth, visual</p>
