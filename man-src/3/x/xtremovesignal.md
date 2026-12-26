---
title: "xtremovesignal(3)"
name: "xtremovesignal"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtremovesignal/"
description: "XtAppAddSignal, XtRemoveSignal, XtNoticeSignal – register and remove a signal source"
---

<p>XtAppAddSignal, XtRemoveSignal, XtNoticeSignal – register and remove a signal source</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtSignalId XtAppAddSignal(XtAppContext <i>app_context</i>, XtSignalCallbackProc <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveSignal(XtSignalId <i>id</i>);</p>
<p>void XtNoticeSignal(XtSignalId <i>id</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the argument that is to be passed to the specified procedure when a signal has been raised.</dd> 
<dt><i>id</i></dt> 
<dd>Specifies the ID returned from the corresponding <b>XtAppAddSignal</b> call.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the procedure that is to be called when the signal has been raised.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAppAddSignal</b> function initiates a mechanism for handling signals within the context of the Intrinsics. Prior to establishing an operating system dependent signal handler the application may call <b>XtAppAddSignal</b> and store the returned <i>id</i> in a place accessible to the signal handler.</p>
<p>Upon receipt of a signal from the operating system, the application may call <b>XtNoticeSignal</b> passing the <i>id</i> returned by the call to <b>XtAppAddSignal</b>.</p>
<p><b>XtNoticeSignal</b> is the only Intrinsics function that can safely be called from a signal handler. If <b>XtNoticeSignal</b> is called multiple times before the Intrinsics are able to invoke the registered callback, the callback is only called once. Logically the Intrinsics maintain “pending” for each registered callback. This flag is initially <b>False</b> and is set to <b>True</b> by <b>XtNoticeSignal</b>; the Intrinsics invoke the callback whenever the flag is <b>True</b>, and the flag is set to <b>False</b> just before the callback is invoked.</p>
<p>The <b>XtRemoveSignal</b> function is called to remove the specified Intrinsics signal handler. The client should disable the source of the signal before calling <b>XtRemoveSignal</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappaddtimeout/">XtAppAddTimeOut</a>(3),<a href="/docs/linux/man/3-xtappaddinput/">XtAppAddInput</a>(3),<a href="/docs/linux/man/3-xtappaddworkproc/">XtAppAddWorkProc</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
