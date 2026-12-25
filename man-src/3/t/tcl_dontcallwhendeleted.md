---
title: "tcl_dontcallwhendeleted(3)"
name: "tcl_dontcallwhendeleted"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_dontcallwhendeleted/"
description: "Tcl_CallWhenDeleted, Tcl_DontCallWhenDeleted – Arrange for callback when interpreter is deleted"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CallWhenDeleted, Tcl_DontCallWhenDeleted - Arrange for callback when interpreter is deleted</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_CallWhenDeleted(interp, proc, clientData)
Tcl_DontCallWhenDeleted(interp, proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter with which to associated callback.</dd> 
<dt>Tcl_InterpDeleteProc <i>*proc</i> (in)</dt> 
<dd>Procedure to call when <i>interp</i> is deleted.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_CallWhenDeleted</b> arranges for <i>proc</i> to be called by <b>Tcl_DeleteInterp</b> if/when <i>interp</i> is deleted at some future time. <i>Proc</i> will be invoked just before the interpreter is deleted, but the interpreter will still be valid at the time of the call. <i>Proc</i> should have arguments and result that match the type <b>Tcl_InterpDeleteProc</b>:</p>
 <pre>typedef void <b>Tcl_InterpDeleteProc</b>(
        ClientData <i>clientData</i>,
        Tcl_Interp *<i>interp</i>);</pre> <p>The <i>clientData</i> and <i>interp</i> parameters are copies of the <i>clientData</i> and <i>interp</i> arguments given to <b>Tcl_CallWhenDeleted</b>. Typically, <i>clientData</i> points to an application-specific data structure that <i>proc</i> uses to perform cleanup when an interpreter is about to go away. <i>Proc</i> does not return a value.</p>
<p><b>Tcl_DontCallWhenDeleted</b> cancels a previous call to <b>Tcl_CallWhenDeleted</b> with the same arguments, so that <i>proc</i> will not be called after all when <i>interp</i> is deleted. If there is no deletion callback that matches <i>interp</i>, <i>proc</i>, and <i>clientData</i> then the call to <b>Tcl_DontCallWhenDeleted</b> has no effect.</p>
<p>Note that if the callback is being used to delete a resource that <i>must</i> be released on exit, <b>Tcl_CreateExitHandler</b> should be used to ensure that a callback is received even if the application terminates without deleting the interpreter.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_createexithandler/">Tcl_CreateExitHandler</a>(3tcl), <a href="/docs/linux/man/3-tcl_createthreadexithandler/">Tcl_CreateThreadExitHandler</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>callback, cleanup, delete, interpreter</p>
