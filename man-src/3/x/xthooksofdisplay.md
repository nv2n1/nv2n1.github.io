---
title: "xthooksofdisplay(3)"
name: "xthooksofdisplay"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xthooksofdisplay/"
description: "XtHooksOfDisplay – external agent access points"
---

<p>XtHooksOfDisplay – external agent access points</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Widget XtHooksOfDisplay(Display* <i>display</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the desired display.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The class of this object is a private, implementation dependent, subclass of Object. The hook object has no parent. The resources of this object are the callback lists for hooks and the read-only resources for getting a list of parentless shells.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
