---
title: "tcl_canceleval(3)"
name: "tcl_canceleval"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_canceleval/"
description: "Tcl_CancelEval, Tcl_Canceled – cancel Tcl scripts"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CancelEval, Tcl_Canceled - cancel Tcl scripts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_CancelEval(interp, resultObjPtr, clientData, flags)
int
Tcl_Canceled(interp, flags)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which to cancel the script.</dd> 
<dt>Tcl_Obj <i>*resultObjPtr</i> (in)</dt> 
<dd>Error message to use in the cancellation, or NULL to use a default message. If not NULL, this object will have its reference count decremented before <b>Tcl_CancelEval</b> returns.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>OR'ed combination of flag bits that specify additional options. For <b>Tcl_CancelEval</b>, only <b>TCL_CANCEL_UNWIND</b> is currently supported. For <b>Tcl_Canceled</b>, only <b>TCL_LEAVE_ERR_MSG</b> and <b>TCL_CANCEL_UNWIND</b> are currently supported.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Currently reserved for future use. It should be set to NULL. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_CancelEval</b> cancels or unwinds the script in progress soon after the next invocation of asynchronous handlers, causing <b>TCL_ERROR</b> to be the return code for that script. This function is thread-safe and may be called from any thread in the process.</p>
<p><b>Tcl_Canceled</b> checks if the script in progress has been canceled and returns <b>TCL_ERROR</b> if it has. Otherwise, <b>TCL_OK</b> is returned. Extensions can use this function to check to see if they should abort a long running command. This function is thread sensitive and may only be called from the thread the interpreter was created in.</p> <h3>FLAG BITS</h3>
<p>Any OR'ed combination of the following values may be used for the <i>flags</i> argument to procedures such as <b>Tcl_CancelEval</b>:</p>
<dl> 
<dt><b>TCL_CANCEL_UNWIND</b></dt> 
<dd>This flag is used by <b>Tcl_CancelEval</b> and <b>Tcl_Canceled</b>. For <b>Tcl_CancelEval</b>, if this flag is set, the script in progress is canceled and the evaluation stack for the interpreter is unwound. For <b>Tcl_Canceled</b>, if this flag is set, the script in progress is considered to be canceled only if the evaluation stack for the interpreter is being unwound.</dd> 
<dt><b>TCL_LEAVE_ERR_MSG</b></dt> 
<dd>This flag is only used by <b>Tcl_Canceled</b>; it is ignored by other procedures. If an error is returned and this bit is set in <i>flags</i>, then an error message will be left in the interpreter's result, where it can be retrieved with <b>Tcl_GetObjResult</b> or <b>Tcl_GetStringResult</b>. If this flag bit is not set then no error message is left and the interpreter's result will not be modified.</dd>
</dl> <h2>SEE ALSO</h2>
<p>interp(3tcl), <a href="/docs/linux/man/3-tcl_eval/">Tcl_Eval</a>(3tcl), TIP 285</p> <h2>KEYWORDS</h2>
<p>cancel, unwind</p>
