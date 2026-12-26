---
title: "xsetlineattributes(3)"
name: "xsetlineattributes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetlineattributes/"
description: "XSetLineAttributes, XSetDashes – GC convenience routines"
---

<p>XSetLineAttributes, XSetDashes – GC convenience routines</p> <h2>SYNTAX</h2>
<p>int XSetLineAttributes(Display *<i>display</i>, GC <i>gc</i>, unsigned int <i>line_width</i>, int <i>line_style</i>, int <i>cap_style</i>, int <i>join_style</i>);</p>
<p>int XSetDashes(Display *<i>display</i>, GC <i>gc</i>, int <i>dash_offset</i>, _Xconst char <i>dash_list</i>[], int <i>n</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>cap_style</i></dt> 
<dd>Specifies the line-style and cap-style you want to set for the specified GC. You can pass <b>CapNotLast</b>, <b>CapButt</b>, <b>CapRound</b>, or <b>CapProjecting</b>.</dd> 
<dt><i>dash_list</i></dt> 
<dd>Specifies the dash-list for the dashed line-style you want to set for the specified GC.</dd> 
<dt><i>dash_offset</i></dt> 
<dd>Specifies the phase of the pattern for the dashed line-style you want to set for the specified GC.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>join_style</i></dt> 
<dd>Specifies the line join-style you want to set for the specified GC. You can pass <b>JoinMiter</b>, <b>JoinRound</b>, or <b>JoinBevel</b>.</dd> 
<dt><i>line_style</i></dt> 
<dd>Specifies the line-style you want to set for the specified GC. You can pass <b>LineSolid</b>, <b>LineOnOffDash</b>, or <b>LineDoubleDash</b>.</dd> 
<dt><i>line_width</i></dt> 
<dd>Specifies the line-width you want to set for the specified GC.</dd> 
<dt><i>n</i></dt> 
<dd>Specifies the number of elements in dash_list.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetLineAttributes</b> function sets the line drawing components in the specified GC.</p>
<p><b>XSetLineAttributes</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XSetDashes</b> function sets the dash-offset and dash-list attributes for dashed line styles in the specified GC. There must be at least one element in the specified dash_list, or a <b>BadValue</b> error results. The initial and alternating elements (second, fourth, and so on) of the dash_list are the even dashes, and the others are the odd dashes. Each element specifies a dash length in pixels. All of the elements must be nonzero, or a <b>BadValue</b> error results. Specifying an odd-length list is equivalent to specifying the same list concatenated with itself to produce an even-length list.</p>
<p>The dash-offset defines the phase of the pattern, specifying how many pixels into the dash-list the pattern should actually begin in any single graphics request. Dashing is continuous through path elements combined with a join-style but is reset to the dash-offset between each sequence of joined lines.</p>
<p>The unit of measure for dashes is the same for the ordinary coordinate system. Ideally, a dash length is measured along the slope of the line, but implementations are only required to match this ideal for horizontal and vertical lines. Failing the ideal semantics, it is suggested that the length be measured along the major axis of the line. The major axis is defined as the x axis for lines drawn at an angle of between -45 and +45 degrees or between 135 and 225 degrees from the x axis. For all other lines, the major axis is the y axis.</p>
<p><b>XSetDashes</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xquerybestsize/">XQueryBestSize</a></b>(3), <b><a href="/docs/linux/man/3-xsetarcmode/">XSetArcMode</a></b>(3), <b><a href="/docs/linux/man/3-xsetcliporigin/">XSetClipOrigin</a></b>(3), <b><a href="/docs/linux/man/3-xsetfillstyle/">XSetFillStyle</a></b>(3), <b><a href="/docs/linux/man/3-xsetfont/">XSetFont</a></b>(3), <b><a href="/docs/linux/man/3-xsetstate/">XSetState</a></b>(3), <b><a href="/docs/linux/man/3-xsettile/">XSetTile</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
