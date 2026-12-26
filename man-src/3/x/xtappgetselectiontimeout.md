---
title: "xtappgetselectiontimeout(3)"
name: "xtappgetselectiontimeout"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappgetselectiontimeout/"
description: "XtAppGetSelectionTimeout, XtAppSetSelectionTimeout – set and obtain selection timeout values"
---

<p>XtAppGetSelectionTimeout, XtAppSetSelectionTimeout – set and obtain selection timeout values</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>unsigned long XtAppGetSelectionTimeout(XtAppContext <i>app_context</i>);</p>
<p>void XtAppSetSelectionTimeout(XtAppContext <i>app_context</i>, unsigned long <i>timeout</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>timeout</i></dt> 
<dd>Specifies the selection timeout in milliseconds.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAppGetSelectionTimeout</b> function returns the current selection timeout value, in milliseconds. The selection timeout is the time within which the two communicating applications must respond to one another. The initial timeout value is set by the <b>selectionTimeout</b> application resource, or, if <b>selectionTimeout</b> is not specified, it defaults to five seconds.</p>
<p>The <b>XtAppSetSelectionTimeout</b> function sets the Intrinsics's selection timeout mechanism. Note that most applications should not set the selection timeout.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtownselection/">XtOwnSelection</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
