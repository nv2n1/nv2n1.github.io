---
title: "tcl_createtimerhandler(3)"
name: "tcl_createtimerhandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_createtimerhandler/"
description: "Tcl_CreateTimerHandler, Tcl_DeleteTimerHandler – call a procedure at a given time"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CreateTimerHandler, Tcl_DeleteTimerHandler - call a procedure at a given time</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_TimerToken
Tcl_CreateTimerHandler(milliseconds, proc, clientData)
Tcl_DeleteTimerHandler(token)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>milliseconds</i> (in)</dt> 
<dd>How many milliseconds to wait before invoking <i>proc</i>.</dd> 
<dt>Tcl_TimerProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke after <i>milliseconds</i> have elapsed.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>.</dd> 
<dt>Tcl_TimerToken <i>token</i> (in)</dt> 
<dd>Token for previously created timer handler (the return value from some previous call to <b>Tcl_CreateTimerHandler</b>). <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_CreateTimerHandler</b> arranges for <i>proc</i> to be invoked at a time <i>milliseconds</i> milliseconds in the future. The callback to <i>proc</i> will be made by <b>Tcl_DoOneEvent</b>, so <b>Tcl_CreateTimerHandler</b> is only useful in programs that dispatch events through <b>Tcl_DoOneEvent</b> or through Tcl commands such as <b>vwait</b>. The call to <i>proc</i> may not be made at the exact time given by <i>milliseconds</i>: it will be made at the next opportunity after that time. For example, if <b>Tcl_DoOneEvent</b> is not called until long after the time has elapsed, or if there are other pending events to process before the call to <i>proc</i>, then the call to <i>proc</i> will be delayed.</p>
<p><i>Proc</i> should have arguments and return value that match the type <b>Tcl_TimerProc</b>:</p>
 <pre>typedef void <b>Tcl_TimerProc</b>(
        ClientData <i>clientData</i>);</pre> <p>The <i>clientData</i> parameter to <i>proc</i> is a copy of the <i>clientData</i> argument given to <b>Tcl_CreateTimerHandler</b> when the callback was created. Typically, <i>clientData</i> points to a data structure containing application-specific information about what to do in <i>proc</i>.</p>
<p><b>Tcl_DeleteTimerHandler</b> may be called to delete a previously created timer handler. It deletes the handler indicated by <i>token</i> so that no call to <i>proc</i> will be made; if that handler no longer exists (e.g. because the time period has already elapsed and <i>proc</i> has been invoked then <b>Tcl_DeleteTimerHandler</b> does nothing. The tokens returned by <b>Tcl_CreateTimerHandler</b> never have a value of NULL, so if NULL is passed to <b>Tcl_DeleteTimerHandler</b> then the procedure does nothing.</p> <h2>SEE ALSO</h2>
<p>after(3tcl), <a href="/docs/linux/man/3-tcl_createfilehandler/">Tcl_CreateFileHandler</a>(3tcl), <a href="/docs/linux/man/3-tcl_dowhenidle/">Tcl_DoWhenIdle</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>callback, clock, handler, timer</p>
