---
title: "xttoolkitthreadinitialize(3)"
name: "xttoolkitthreadinitialize"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xttoolkitthreadinitialize/"
description: "XtToolkitThreadInitialize – initialize the toolkit for multiple threads"
---

<p>XtToolkitThreadInitialize – initialize the toolkit for multiple threads</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Boolean XtToolkitThreadInitialize(void);</p> <h2>DESCRIPTION</h2>
<p>If <b>XtToolkitThreadInitialize</b> was previously called, it returns. The application programmer must ensure that two or more threads do not simultaneously attempt to call <b>XtToolkitThreadInitialize</b>; the effect of this is undefined. <b>XtToolkitThreadInitialize</b> returns <b>True</b> if the host operating system has threads and the Intrinsics are thread safe.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
