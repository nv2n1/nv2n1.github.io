---
title: "xtremovetimeout(3)"
name: "xtremovetimeout"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtremovetimeout/"
description: "XtAppAddTimeOut, XtRemoveTimeOut – register and remove timeouts"
---

<p>XtAppAddTimeOut, XtRemoveTimeOut – register and remove timeouts</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtIntervalId XtAppAddTimeOut(XtAppContext <i>app_context</i>, unsigned long <i>interval</i>, XtTimerCallbackProc <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveTimeOut(XtIntervalId <i>timer</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context for which the timer is to be set.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the argument that is to be passed to the specified procedure when handling the callback.</dd> 
<dt><i>interval</i></dt> 
<dd>Specifies the time interval in milliseconds.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the procedure that is to be called when time expires.</dd> 
<dt><i>timer</i></dt> 
<dd>Specifies the ID for the timeout request to be destroyed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAppAddTimeOut</b> function creates a timeout and returns an identifier for it. The timeout value is set to interval. The callback procedure is called when the time interval elapses, and then the timeout is removed.</p>
<p>The <b>XtRemoveTimeOut</b> function removes the timeout. Note that timeouts are automatically removed once they trigger.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappaddinput/">XtAppAddInput</a>(3),<a href="/docs/linux/man/3-xtappaddsignal/">XtAppAddSignal</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
