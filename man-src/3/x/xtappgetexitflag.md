---
title: "xtappgetexitflag(3)"
name: "xtappgetexitflag"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappgetexitflag/"
description: "XtAppSetExitFlag, XtAppGetExitFlag – thread support functions"
---

<p>XtAppSetExitFlag, XtAppGetExitFlag – thread support functions</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAppSetExitFlag(XtAppContext <i>app_context</i>);</p>
<p>Boolean XtAppGetExitFlag(XtAppContext <i>app_context</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>To indicate that an application context should exit, use <b>XtAppSetExitFlag</b>.</p>
<p>To test the exit status of an application context, use <b>XtAppGetExitFlag</b>.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
