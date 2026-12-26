---
title: "xtappunlock(3)"
name: "xtappunlock"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappunlock/"
description: "XtAppLock, XtAppUnlock – lock and unlock application context"
---

<p>XtAppLock, XtAppUnlock – lock and unlock application context</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAppLock(XtAppContext <i>app_context</i>);</p>
<p>void XtAppUnlock(XtAppContext <i>app_context</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtAppLock</b> locks the application context including all its related displays and widgets.</p>
<p><b>XtAppUnlock</b> unlocks the application context.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
