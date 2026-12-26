---
title: "xtgetapplicationnameandclass(3)"
name: "xtgetapplicationnameandclass"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetapplicationnameandclass/"
description: "XtGetApplicationNameAndClass – retrieve application name and class"
---

<p>XtGetApplicationNameAndClass – retrieve application name and class</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGetApplicationNameAndClass(Display* <i>display</i>, String* <i>name_return</i>, String* <i>class_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies an open display connection that has been initialized with <b>XtDisplayInitialize</b>.</dd> 
<dt><i>name_return</i></dt> 
<dd>Returns the application name.</dd> 
<dt><i>class_return</i></dt> 
<dd>Returns the application class.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtGetApplicationNameAndClass</b> returns the application name and class passed to <b>XtDisplayInitialize</b> for the specified display. If the display was never initialized or has been closed, the result is undefined. The returned strings are owned by the Intrinsics and must not be modified or freed by the caller.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xtdisplayinitialize/">XtDisplayInitialize</a></b>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
