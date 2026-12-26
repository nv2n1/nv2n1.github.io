---
title: "xtsetwarninghandler(3)"
name: "xtsetwarninghandler"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetwarninghandler/"
description: "XtError, XtSetErrorHandler, XtSetWarningHandler, XtWarning – low-level error handlers"
---

<p>XtError, XtSetErrorHandler, XtSetWarningHandler, XtWarning – low-level error handlers</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtError(const char *<i>message</i>);</p>
<p>void XtSetErrorHandler(XtErrorHandler <i>handler</i>);</p>
<p>void XtSetWarningHandler(XtErrorHandler <i>handler</i>);</p>
<p>void XtWarning(const char *<i>message</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>message</i></dt> 
<dd>Specifies the nonfatal error message that is to be reported.</dd> 
<dt><i>handler</i></dt> 
<dd>Specifies the new fatal error procedure, which should not return, or the nonfatal error procedure, which usually returns.</dd> 
<dt><i>message</i></dt> 
<dd>Specifies the message that is to be reported.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtError</b> function has been superceded by <b>XtAppError</b>.</p>
<p>The <b>XtSetErrorHandler</b> function has been superceded by <b>XtAppSetErrorHandler</b>.</p>
<p>The <b>XtSetWarningHandler</b> function has been superceded by <b>XtAppSetWarningHandler</b>.</p>
<p>The <b>XtWarning</b> function has been superceded by <b>XtAppWarning</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xtapperror/">XtAppError</a></b>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
