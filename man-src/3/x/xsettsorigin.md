---
title: "xsettsorigin(3)"
name: "xsettsorigin"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsettsorigin/"
description: "XSetTile, XSetStipple, XSetTSOrigin – GC convenience routines"
---

<p>XSetTile, XSetStipple, XSetTSOrigin – GC convenience routines</p> <h2>SYNTAX</h2>
<p>int XSetTile(Display *<i>display</i>, GC <i>gc</i>, Pixmap <i>tile</i>);</p>
<p>int XSetStipple(Display *<i>display</i>, GC <i>gc</i>, Pixmap <i>stipple</i>);</p>
<p>int XSetTSOrigin(Display *<i>display</i>, GC <i>gc</i>, int <i>ts_x_origin</i>, int <i>ts_y_origin</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>stipple</i></dt> 
<dd>Specifies the stipple you want to set for the specified GC.</dd> 
<dt><i>tile</i></dt> 
<dd>Specifies the fill tile you want to set for the specified GC.</dd> 
<dt><i>ts_x_origin</i></dt> 
<dd></dd> 
<dt><i>ts_y_origin</i></dt> 
<dd>Specify the x and y coordinates of the tile and stipple origin.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetTile</b> function sets the fill tile in the specified GC. The tile and GC must have the same depth, or a <b>BadMatch</b> error results.</p>
<p><b>XSetTile</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, <b>BadMatch</b>, and <b>BadPixmap</b> errors.</p>
<p>The <b>XSetStipple</b> function sets the stipple in the specified GC. The stipple must have a depth of one, or a <b>BadMatch</b> error results.</p>
<p><b>XSetStipple</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, <b>BadMatch</b>, and <b>BadPixmap</b> errors.</p>
<p>The <b>XSetTSOrigin</b> function sets the tile/stipple origin in the specified GC. When graphics requests call for tiling or stippling, the parent's origin will be interpreted relative to whatever destination drawable is specified in the graphics request.</p>
<p><b>XSetTSOrigin</b> can generate <b>BadAlloc</b> and <b>BadGC</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadPixmap</b></dt> 
<dd>A value for a Pixmap argument does not name a defined Pixmap.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xquerybestsize/">XQueryBestSize</a></b>(3), <b><a href="/docs/linux/man/3-xsetarcmode/">XSetArcMode</a></b>(3), <b><a href="/docs/linux/man/3-xsetcliporigin/">XSetClipOrigin</a></b>(3), <b><a href="/docs/linux/man/3-xsetfillstyle/">XSetFillStyle</a></b>(3), <b><a href="/docs/linux/man/3-xsetfont/">XSetFont</a></b>(3), <b><a href="/docs/linux/man/3-xsetlineattributes/">XSetLineAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xsetstate/">XSetState</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
