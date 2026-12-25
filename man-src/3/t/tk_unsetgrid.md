---
title: "tk_unsetgrid(3)"
name: "tk_unsetgrid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_unsetgrid/"
description: "Tk_SetGrid, Tk_UnsetGrid – control the grid for interactive resizing"
---

<p>Tk_SetGrid, Tk_UnsetGrid – control the grid for interactive resizing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_SetGrid(tkwin, reqWidth, reqHeight, widthInc, heightInc)
Tk_UnsetGrid(tkwin)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd> 
<dt>int <i>reqWidth</i> (in)</dt> 
<dd>Width in grid units that corresponds to the pixel dimension <i>tkwin</i> has requested via <b>Tk_GeometryRequest</b>.</dd> 
<dt>int <i>reqHeight</i> (in)</dt> 
<dd>Height in grid units that corresponds to the pixel dimension <i>tkwin</i> has requested via <b>Tk_GeometryRequest</b>.</dd> 
<dt>int <i>widthInc</i> (in)</dt> 
<dd>Width of one grid unit, in pixels.</dd> 
<dt>int <i>heightInc</i> (in)</dt> 
<dd>Height of one grid unit, in pixels.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_SetGrid</b> turns on gridded geometry management for <i>tkwin</i>'s toplevel window and specifies the geometry of the grid. <b>Tk_SetGrid</b> is typically invoked by a widget when its <b>setGrid</b> option is true. It restricts interactive resizing of <i>tkwin</i>'s toplevel window so that the space allocated to the toplevel is equal to its requested size plus or minus even multiples of <i>widthInc</i> and <i>heightInc</i>. Furthermore, the <i>reqWidth</i> and <i>reqHeight</i> values are passed to the window manager so that it can report the window's size in grid units during interactive resizes. If <i>tkwin</i>'s configuration changes (e.g., the size of a grid unit changes) then the widget should invoke <b>Tk_SetGrid</b> again with the new information.</p>
<p><b>Tk_UnsetGrid</b> cancels gridded geometry management for <i>tkwin</i>'s toplevel window.</p>
<p>For each toplevel window there can be at most one internal window with gridding enabled. If <b>Tk_SetGrid</b> or <b>Tk_UnsetGrid</b> is invoked when some other window is already controlling gridding for <i>tkwin</i>'s toplevel, the calls for the new window have no effect.</p>
<p>See the <b>wm</b> manual entry for additional information on gridded geometry management.</p> <h2>KEYWORDS</h2>
<p>grid, window, window manager</p>
