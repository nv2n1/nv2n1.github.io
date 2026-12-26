---
title: "xsetfillstyle(3)"
name: "xsetfillstyle"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetfillstyle/"
description: "XSetFillStyle, XSetFillRule – GC convenience routines"
---

<p>XSetFillStyle, XSetFillRule – GC convenience routines</p> <h2>SYNTAX</h2>
<p>int XSetFillStyle(Display *<i>display</i>, GC <i>gc</i>, int <i>fill_style</i>);</p>
<p>int XSetFillRule(Display *<i>display</i>, GC <i>gc</i>, int <i>fill_rule</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>fill_rule</i></dt> 
<dd>Specifies the fill-rule you want to set for the specified GC. You can pass <b>EvenOddRule</b> or <b>WindingRule</b>.</dd> 
<dt><i>fill_style</i></dt> 
<dd>Specifies the fill-style you want to set for the specified GC. You can pass <b>FillSolid</b>, <b>FillTiled</b>, <b>FillStippled</b>, or <b>FillOpaqueStippled</b>.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetFillStyle</b> function sets the fill-style in the specified GC.</p>
<p><b>XSetFillStyle</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XSetFillRule</b> function sets the fill-rule in the specified GC.</p>
<p><b>XSetFillRule</b> can generate <b>BadAlloc</b>, <b>BadGC</b>, and <b>BadValue</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xquerybestsize/">XQueryBestSize</a></b>(3), <b><a href="/docs/linux/man/3-xsetarcmode/">XSetArcMode</a></b>(3), <b><a href="/docs/linux/man/3-xsetcliporigin/">XSetClipOrigin</a></b>(3), <b><a href="/docs/linux/man/3-xsetfont/">XSetFont</a></b>(3), <b><a href="/docs/linux/man/3-xsetlineattributes/">XSetLineAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xsetstate/">XSetState</a></b>(3), <b><a href="/docs/linux/man/3-xsettile/">XSetTile</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
