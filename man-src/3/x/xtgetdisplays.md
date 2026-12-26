---
title: "xtgetdisplays(3)"
name: "xtgetdisplays"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetdisplays/"
description: "XtGetDisplays – retrieve a list of displays associated with an application context"
---

<p>XtGetDisplays – retrieve a list of displays associated with an application context</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGetDisplays(XtAppContext <i>app_context</i>, Display ***<i>dpy_return</i>, Cardinal* <i>num_dpy_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>dpy_return</i></dt> 
<dd>Returns a list of open X display connections in the specified application context.</dd> 
<dt><i>num_dpy_return</i></dt> 
<dd>Returns the count of open X display connections in <i>dpy_return</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>To free the list of displays, use <b>XtFree</b>.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
