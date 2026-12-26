---
title: "xtsetmulticlicktime(3)"
name: "xtsetmulticlicktime"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetmulticlicktime/"
description: "XtSetMultiClickTime, XtGetMultiClickTime – set and get multi-click times"
---

<p>XtSetMultiClickTime, XtGetMultiClickTime – set and get multi-click times</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtSetMultiClickTime(Display* <i>display</i>, int <i>time</i>);</p>
<p>int XtGetMultiClickTime(Display* <i>display</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display connection.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the multi-click time in milliseconds.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtSetMultiClickTime</b> sets the time interval used by the translation manager to determine when multiple events are interpreted as a repeated event.</p>
<p><b>XtGetMultiClickTime</b> returns the time in milliseconds that the translation manager uses to determine if multiple events are to be interpreted as a repeated event for purposes of matching a translation entry containing a repeat count.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
