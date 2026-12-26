---
title: "xundefinecursor(3)"
name: "xundefinecursor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xundefinecursor/"
description: "XDefineCursor, XUndefineCursor – define cursors"
---

<p>XDefineCursor, XUndefineCursor – define cursors</p> <h2>SYNTAX</h2>
<p>int XDefineCursor(Display *<i>display</i>, Window <i>w</i>, Cursor <i>cursor</i>);</p>
<p>int XUndefineCursor(Display *<i>display</i>, Window <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>cursor</i></dt> 
<dd>Specifies the cursor that is to be displayed or <b>None</b>.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If a cursor is set, it will be used when the pointer is in the window. If the cursor is <b>None</b>, it is equivalent to <b>XUndefineCursor</b>.</p>
<p><b>XDefineCursor</b> can generate <b>BadCursor</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XUndefineCursor</b> function undoes the effect of a previous <b>XDefineCursor</b> for this window. When the pointer is in the window, the parent's cursor will now be used. On the root window, the default cursor is restored.</p>
<p><b>XUndefineCursor</b> can generate a <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadCursor</b></dt> 
<dd>A value for a Cursor argument does not name a defined Cursor.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreatefontcursor/">XCreateFontCursor</a></b>(3), <b><a href="/docs/linux/man/3-xrecolorcursor/">XRecolorCursor</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
