---
title: "xsetfont(3)"
name: "xsetfont"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetfont/"
description: "XSetFont – GC convenience routines"
---

<p>XSetFont – GC convenience routines</p> <h2>SYNTAX</h2>
<p>int XSetFont(Display *<i>display</i>, GC <i>gc</i>, Font <i>font</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>font</i></dt> 
<dd>Specifies the font.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetFont</b> function sets the current font in the specified GC.</p>
<p><b>XSetFont</b> can generate <b>BadAlloc</b>, <b>BadFont</b>, and <b>BadGC</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadFont</b></dt> 
<dd>A value for a Font or GContext argument does not name a defined Font.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xquerybestsize/">XQueryBestSize</a></b>(3), <b><a href="/docs/linux/man/3-xsetarcmode/">XSetArcMode</a></b>(3), <b><a href="/docs/linux/man/3-xsetcliporigin/">XSetClipOrigin</a></b>(3), <b><a href="/docs/linux/man/3-xsetfillstyle/">XSetFillStyle</a></b>(3), <b><a href="/docs/linux/man/3-xsetlineattributes/">XSetLineAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xsetstate/">XSetState</a></b>(3), <b><a href="/docs/linux/man/3-xsettile/">XSetTile</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
