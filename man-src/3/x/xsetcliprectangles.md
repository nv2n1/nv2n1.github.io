---
title: "xsetcliprectangles(3)"
name: "xsetcliprectangles"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetcliprectangles/"
description: "XSetClipOrigin, XSetClipMask, XSetClipRectangles – GC convenience routines"
---

<p>XSetClipOrigin, XSetClipMask, XSetClipRectangles – GC convenience routines</p> <h2>SYNTAX</h2>
<p>int XSetClipOrigin(Display *<i>display</i>, GC <i>gc</i>, int <i>clip_x_origin</i>, int <i>clip_y_origin</i>);</p>
<p>int XSetClipMask(Display *<i>display</i>, GC <i>gc</i>, Pixmap <i>pixmap</i>);</p>
<p>int XSetClipRectangles(Display *<i>display</i>, GC <i>gc</i>, int <i>clip_x_origin</i>, int <i>clip_y_origin</i>, XRectangle <i>rectangles</i>[], int <i>n</i>, int <i>ordering</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>clip_x_origin</i></dt> 
<dd></dd> 
<dt><i>clip_y_origin</i></dt> 
<dd>Specify the x and y coordinates of the clip-mask origin.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>n</i></dt> 
<dd>Specifies the number of rectangles.</dd> 
<dt><i>ordering</i></dt> 
<dd>Specifies the ordering relations on the rectangles. You can pass <b>Unsorted</b>, <b>YSorted</b>, <b>YXSorted</b>, or <b>YXBanded</b>.</dd> 
<dt><i>pixmap</i></dt> 
<dd>Specifies the pixmap or <b>None</b>.</dd> 
<dt><i>rectangles</i></dt> 
<dd>Specifies an array of rectangles that define the clip-mask.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetClipOrigin</b> function sets the clip origin in the specified GC. The clip-mask origin is interpreted relative to the origin of whatever destination drawable is specified in the graphics request.</p>
<p><b>XSetClipOrigin</b> can generate <b>BadAlloc</b> and <b>BadGC</b> errors.</p>
<p>The <b>XSetClipMask</b> function sets the clip-mask in the specified GC to the specified pixmap. If the clip-mask is set to <b>None</b>, the pixels are are always drawn (regardless of the clip-origin).</p>
<p><b>XSetClipMask</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, <b>BadMatch</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XSetClipRectangles</b> function changes the clip-mask in the specified GC to the specified list of rectangles and sets the clip origin. The output is clipped to remain contained within the rectangles. The clip-origin is interpreted relative to the origin of whatever destination drawable is specified in a graphics request. The rectangle coordinates are interpreted relative to the clip-origin. The rectangles should be nonintersecting, or the graphics results will be undefined. Note that the list of rectangles can be empty, which effectively disables output. This is the opposite of passing <b>None</b> as the clip-mask in <b>XCreateGC</b>, <b>XChangeGC</b>, and <b>XSetClipMask</b>.</p>
<p>If known by the client, ordering relations on the rectangles can be specified with the ordering argument. This may provide faster operation by the server. If an incorrect ordering is specified, the X server may generate a <b>BadMatch</b> error, but it is not required to do so. If no error is generated, the graphics results are undefined. <b>Unsorted</b> means the rectangles are in arbitrary order. <b>YSorted</b> means that the rectangles are nondecreasing in their Y origin. <b>YXSorted</b> additionally constrains <b>YSorted</b> order in that all rectangles with an equal Y origin are nondecreasing in their X origin. <b>YXBanded</b> additionally constrains <b>YXSorted</b> by requiring that, for every possible Y scanline, all rectangles that include that scanline have an identical Y origins and Y extents.</p>
<p><b>XSetClipRectangles</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, <b>BadMatch</b>, and <b>BadValue</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xdrawrectangle/">XDrawRectangle</a></b>(3), <b><a href="/docs/linux/man/3-xquerybestsize/">XQueryBestSize</a></b>(3), <b><a href="/docs/linux/man/3-xsetarcmode/">XSetArcMode</a></b>(3), <b><a href="/docs/linux/man/3-xsetfillstyle/">XSetFillStyle</a></b>(3), <b><a href="/docs/linux/man/3-xsetfont/">XSetFont</a></b>(3), <b><a href="/docs/linux/man/3-xsetlineattributes/">XSetLineAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xsetstate/">XSetState</a></b>(3), <b><a href="/docs/linux/man/3-xsettile/">XSetTile</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
