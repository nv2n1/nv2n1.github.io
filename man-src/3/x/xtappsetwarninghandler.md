---
title: "xtappsetwarninghandler(3)"
name: "xtappsetwarninghandler"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappsetwarninghandler/"
description: "XtAppError, XtAppSetErrorHandler, XtAppSetWarningHandler, XtAppWarning – low-level error handlers"
---

<p>XtAppError, XtAppSetErrorHandler, XtAppSetWarningHandler, XtAppWarning – low-level error handlers</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAppError(XtAppContext <i>app_context</i>, const char *<i>message</i>);</p>
<p>XtErrorHandler XtAppSetErrorHandler(XtAppContext <i>app_context</i>, XtErrorHandler <i>handler</i>);</p>
<p>XtErrorHandler XtAppSetWarningHandler(XtAppContext <i>app_context</i>, XtErrorHandler <i>handler</i>);</p>
<p>void XtAppWarning(XtAppContext <i>app_context</i>, const char *<i>message</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>message</i></dt> 
<dd>Specifies the nonfatal error message that is to be reported.</dd> 
<dt><i>handler</i></dt> 
<dd>Specifies the new fatal error procedure, which should not return, or the nonfatal error procedure, which usually returns.</dd> 
<dt><i>message</i></dt> 
<dd>Specifies the message that is to be reported.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAppError</b> function calls the installed error procedure and passes the specified message.</p>
<p>The <b>XtAppSetErrorHandler</b> function registers the specified procedure, which is called when a fatal error condition occurs.</p>
<p>The <b>XtAppSetWarningHandler</b> registers the specified procedure, which is called when a nonfatal error condition occurs.</p>
<p>The <b>XtAppWarning</b> function calls the installed nonfatal error procedure and passes the specified message.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappgeterrordatabase/">XtAppGetErrorDatabase</a>(3), <a href="/docs/linux/man/3-xtapperrormsg/">XtAppErrorMsg</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
