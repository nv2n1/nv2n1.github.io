---
title: "tcl_cancelidlecall(3)"
name: "tcl_cancelidlecall"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_cancelidlecall/"
description: "Tcl_DoWhenIdle, Tcl_CancelIdleCall – invoke a procedure when there are no pending events"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_DoWhenIdle, Tcl_CancelIdleCall - invoke a procedure when there are no pending events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_DoWhenIdle(proc, clientData)
Tcl_CancelIdleCall(proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_IdleProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_DoWhenIdle</b> arranges for <i>proc</i> to be invoked when the application becomes idle. The application is considered to be idle when <b>Tcl_DoOneEvent</b> has been called, could not find any events to handle, and is about to go to sleep waiting for an event to occur. At this point all pending <b>Tcl_DoWhenIdle</b> handlers are invoked. For each call to <b>Tcl_DoWhenIdle</b> there will be a single call to <i>proc</i>; after <i>proc</i> is invoked the handler is automatically removed. <b>Tcl_DoWhenIdle</b> is only usable in programs that use <b>Tcl_DoOneEvent</b> to dispatch events.</p>
<p><i>Proc</i> should have arguments and result that match the type <b>Tcl_IdleProc</b>:</p>
 <pre>typedef void <b>Tcl_IdleProc</b>(
        ClientData <i>clientData</i>);</pre> <p>The <i>clientData</i> parameter to <i>proc</i> is a copy of the <i>clientData</i> argument given to <b>Tcl_DoWhenIdle</b>. Typically, <i>clientData</i> points to a data structure containing application-specific information about what <i>proc</i> should do.</p>
<p><b>Tcl_CancelIdleCall</b> may be used to cancel one or more previous calls to <b>Tcl_DoWhenIdle</b>: if there is a <b>Tcl_DoWhenIdle</b> handler registered for <i>proc</i> and <i>clientData</i>, then it is removed without invoking it. If there is more than one handler on the idle list that refers to <i>proc</i> and <i>clientData</i>, all of the handlers are removed. If no existing handlers match <i>proc</i> and <i>clientData</i> then nothing happens.</p>
<p><b>Tcl_DoWhenIdle</b> is most useful in situations where (a) a piece of work will have to be done but (b) it is possible that something will happen in the near future that will change what has to be done or require something different to be done. <b>Tcl_DoWhenIdle</b> allows the actual work to be deferred until all pending events have been processed. At this point the exact work to be done will presumably be known and it can be done exactly once.</p>
<p>For example, <b>Tcl_DoWhenIdle</b> might be used by an editor to defer display updates until all pending commands have been processed. Without this feature, redundant redisplays might occur in some situations, such as the processing of a command file.</p> <h2>BUGS</h2>
<p>At present it is not safe for an idle callback to reschedule itself continuously. This will interact badly with certain features of Tk that attempt to wait for all idle callbacks to complete. If you would like for an idle callback to reschedule itself continuously, it is better to use a timer handler with a zero timeout period.</p> <h2>SEE ALSO</h2>
<p>after(3tcl), <a href="/docs/linux/man/3-tcl_createfilehandler/">Tcl_CreateFileHandler</a>(3tcl), <a href="/docs/linux/man/3-tcl_createtimerhandler/">Tcl_CreateTimerHandler</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>callback, defer, idle callback</p>
