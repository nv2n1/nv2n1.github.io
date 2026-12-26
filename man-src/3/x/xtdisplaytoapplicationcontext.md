---
title: "xtdisplaytoapplicationcontext(3)"
name: "xtdisplaytoapplicationcontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtdisplaytoapplicationcontext/"
description: "XtDisplayToApplicationContext – obtain an application context"
---

<p>XtDisplayToApplicationContext – obtain an application context</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtAppContext XtDisplayToApplicationContext(Display* <i>dpy</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the display that you want the application context for.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtDisplayToApplicationContext</b> function returns the application context for the specified display.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
