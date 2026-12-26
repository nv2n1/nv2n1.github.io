---
title: "tk_getvrootgeometry(3)"
name: "tk_getvrootgeometry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getvrootgeometry/"
description: "Tk_GetVRootGeometry – Get location and size of virtual root for window"
---

<p>Tk_GetVRootGeometry – Get location and size of virtual root for window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_GetVRootGeometry(tkwin, xPtr, yPtr, widthPtr, heightPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window whose virtual root is to be queried.</dd> 
<dt>int <i>xPtr</i> (out)</dt> 
<dd>Points to word in which to store x-offset of virtual root.</dd> 
<dt>int <i>yPtr</i> (out)</dt> 
<dd>Points to word in which to store y-offset of virtual root.</dd> 
<dt>int <i>widthPtr</i> (out)</dt> 
<dd>Points to word in which to store width of virtual root.</dd> 
<dt>int <i>heightPtr</i> (out)</dt> 
<dd>Points to word in which to store height of virtual root.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetVRootGeometry</b> returns geometry information about the virtual root window associated with <i>tkwin</i>. The “associated” virtual root is the one in which <i>tkwin</i>'s nearest top-level ancestor (or <i>tkwin</i> itself if it is a top-level window) has been reparented by the window manager. This window is identified by a <b>__SWM_ROOT</b> or <b>__WM_ROOT</b> property placed on the top-level window by the window manager. If <i>tkwin</i> is not associated with a virtual root (e.g. because the window manager does not use virtual roots) then *<i>xPtr</i> and *<i>yPtr</i> will be set to 0 and *<i>widthPtr</i> and *<i>heightPtr</i> will be set to the dimensions of the screen containing <i>tkwin</i>.</p> <h2>KEYWORDS</h2>
<p>geometry, height, location, virtual root, width, window manager</p>
