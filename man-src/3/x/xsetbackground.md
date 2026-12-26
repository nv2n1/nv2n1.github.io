---
title: "xsetbackground(3)"
name: "xsetbackground"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetbackground/"
description: "XSetState, XSetFunction, XSetPlaneMask, XSetForeground, XSetBackground – GC convenience routines"
---

<p>XSetState, XSetFunction, XSetPlaneMask, XSetForeground, XSetBackground – GC convenience routines</p> <h2>SYNTAX</h2>
<p>int XSetState(Display *<i>display</i>, GC <i>gc</i>, unsigned long <i>foreground</i>, unsigned long <i>background</i>, int <i>function</i>, unsigned long <i>plane_mask</i>);</p>
<p>int XSetFunction(Display *<i>display</i>, GC <i>gc</i>, int <i>function</i>);</p>
<p>int XSetPlaneMask(Display *<i>display</i>, GC <i>gc</i>, unsigned long <i>plane_mask</i>);</p>
<p>int XSetForeground(Display *<i>display</i>, GC <i>gc</i>, unsigned long <i>foreground</i>);</p>
<p>int XSetBackground(Display *<i>display</i>, GC <i>gc</i>, unsigned long <i>background</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>background</i></dt> 
<dd>Specifies the background you want to set for the specified GC.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>foreground</i></dt> 
<dd>Specifies the foreground you want to set for the specified GC.</dd> 
<dt><i>function</i></dt> 
<dd>Specifies the function you want to set for the specified GC.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>plane_mask</i></dt> 
<dd>Specifies the plane mask.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetState</b> function sets the foreground, background, plane mask, and function components for the specified GC.</p>
<p><b>XSetState</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p>
<p><b>XSetFunction</b> sets a specified value in the specified GC.</p>
<p><b>XSetFunction</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XSetPlaneMask</b> function sets the plane mask in the specified GC.</p>
<p><b>XSetPlaneMask</b> can generate <b>BadAlloc</b> and <b>BadGC</b> errors.</p>
<p>The <b>XSetForeground</b> function sets the foreground in the specified GC.</p>
<p><b>XSetForeground</b> can generate <b>BadAlloc</b> and <b>BadGC</b> errors.</p>
<p>The <b>XSetBackground</b> function sets the background in the specified GC.</p>
<p><b>XSetBackground</b> can generate <b>BadAlloc</b> and <b>BadGC</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xquerybestsize/">XQueryBestSize</a></b>(3), <b><a href="/docs/linux/man/3-xsetarcmode/">XSetArcMode</a></b>(3), <b><a href="/docs/linux/man/3-xsetcliporigin/">XSetClipOrigin</a></b>(3), <b><a href="/docs/linux/man/3-xsetfillstyle/">XSetFillStyle</a></b>(3), <b><a href="/docs/linux/man/3-xsetfont/">XSetFont</a></b>(3), <b><a href="/docs/linux/man/3-xsetlineattributes/">XSetLineAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xsettile/">XSetTile</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
