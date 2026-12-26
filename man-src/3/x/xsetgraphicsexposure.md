---
title: "xsetgraphicsexposure(3)"
name: "xsetgraphicsexposure"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetgraphicsexposure/"
description: "XSetArcMode, XSetSubwindowMode, XSetGraphicsExposure – GC convenience routines"
---

<p>XSetArcMode, XSetSubwindowMode, XSetGraphicsExposure – GC convenience routines</p> <h2>SYNTAX</h2>
<p>int XSetArcMode(Display *<i>display</i>, GC <i>gc</i>, int <i>arc_mode</i>);</p>
<p>int XSetSubwindowMode(Display *<i>display</i>, GC <i>gc</i>, int <i>subwindow_mode</i>);</p>
<p>int XSetGraphicsExposures(Display *<i>display</i>, GC <i>gc</i>, Bool <i>graphics_exposures</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>arc_mode</i></dt> 
<dd>Specifies the arc mode. You can pass <b>ArcChord</b> or <b>ArcPieSlice</b>.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>graphics_exposures</i></dt> 
<dd>Specifies a Boolean value that indicates whether you want <b>GraphicsExpose</b> and <b>NoExpose</b> events to be reported when calling <b>XCopyArea</b> and <b>XCopyPlane</b> with this GC.</dd> 
<dt><i>subwindow_mode</i></dt> 
<dd>Specifies the subwindow mode. You can pass <b>ClipByChildren</b> or <b>IncludeInferiors</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetArcMode</b> function sets the arc mode in the specified GC.</p>
<p><b>XSetArcMode</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XSetSubwindowMode</b> function sets the subwindow mode in the specified GC.</p>
<p><b>XSetSubwindowMode</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XSetGraphicsExposures</b> function sets the graphics-exposures flag in the specified GC.</p>
<p><b>XSetGraphicsExposures</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcopyarea/">XCopyArea</a></b>(3), <b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xquerybestsize/">XQueryBestSize</a></b>(3), <b><a href="/docs/linux/man/3-xsetcliporigin/">XSetClipOrigin</a></b>(3), <b><a href="/docs/linux/man/3-xsetfillstyle/">XSetFillStyle</a></b>(3), <b><a href="/docs/linux/man/3-xsetfont/">XSetFont</a></b>(3), <b><a href="/docs/linux/man/3-xsetlineattributes/">XSetLineAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xsetstate/">XSetState</a></b>(3), <b><a href="/docs/linux/man/3-xsettile/">XSetTile</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
