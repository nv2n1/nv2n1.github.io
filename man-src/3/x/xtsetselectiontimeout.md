---
title: "xtsetselectiontimeout(3)"
name: "xtsetselectiontimeout"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetselectiontimeout/"
description: "XtGetSelectionTimeout, XtSetSelectionTimeout – set and obtain selection timeout values"
---

<p>XtGetSelectionTimeout, XtSetSelectionTimeout – set and obtain selection timeout values</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>unsigned long XtGetSelectionTimeout(void);</p>
<p>void XtSetSelectionTimeout(unsigned long <i>timeout</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>timeout</i></dt> 
<dd>Specifies the selection timeout in milliseconds.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtGetSelectionTimeout</b> function has been superceded by <b>XtAppGetSelectionTimeout</b>.</p>
<p>The <b>XtSetSelectionTimeout</b> function has been superceded by <b>XtAppSetSelectionTimeout</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xtappgetselectiontimeout/">XtAppGetSelectionTimeout</a></b>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
