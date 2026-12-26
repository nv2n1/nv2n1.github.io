---
title: "tk_getrootcoords(3)"
name: "tk_getrootcoords"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getrootcoords/"
description: "Tk_GetRootCoords – Compute root-window coordinates of window"
---

<p>Tk_GetRootCoords – Compute root-window coordinates of window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_GetRootCoords(tkwin, xPtr, yPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd> 
<dt>int <i>*xPtr</i> (out)</dt> 
<dd>Pointer to location in which to store root-window x-coordinate corresponding to left edge of <i>tkwin</i>'s border.</dd> 
<dt>int <i>*yPtr</i> (out)</dt> 
<dd>Pointer to location in which to store root-window y-coordinate corresponding to top edge of <i>tkwin</i>'s border.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure scans through the structural information maintained by Tk to compute the root-window coordinates corresponding to the upper-left corner of <i>tkwin</i>'s border. If <i>tkwin</i> has no border, then <b>Tk_GetRootCoords</b> returns the root-window coordinates corresponding to location (0,0) in <i>tkwin</i>. <b>Tk_GetRootCoords</b> is relatively efficient, since it does not have to communicate with the X server.</p> <h2>KEYWORDS</h2>
<p>coordinates, root window</p>
