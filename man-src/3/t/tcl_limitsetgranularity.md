---
title: "tcl_limitsetgranularity(3)"
name: "tcl_limitsetgranularity"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_limitsetgranularity/"
description: "Tcl_LimitAddHandler, Tcl_LimitCheck, Tcl_LimitExceeded, Tcl_LimitGetCommands, Tcl_LimitGetGranularity, Tcl_LimitGetTime, Tcl_LimitReady, Tcl_LimitRemoveHandler, Tcl_LimitSetCommands, Tcl_LimitSetGranularity, Tcl_LimitSetTime, Tcl_LimitTypeEnabled, Tcl_LimitTypeExceeded, Tcl_LimitTypeReset, Tcl_LimitTypeSet – manage and check resource limits on interpreters"
---

<p>Tcl_LimitAddHandler, Tcl_LimitCheck, Tcl_LimitExceeded, Tcl_LimitGetCommands, Tcl_LimitGetGranularity, Tcl_LimitGetTime, Tcl_LimitReady, Tcl_LimitRemoveHandler, Tcl_LimitSetCommands, Tcl_LimitSetGranularity, Tcl_LimitSetTime, Tcl_LimitTypeEnabled, Tcl_LimitTypeExceeded, Tcl_LimitTypeReset, Tcl_LimitTypeSet - manage and check resource limits on interpreters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_LimitCheck(interp)
int
Tcl_LimitReady(interp)
int
Tcl_LimitExceeded(interp)
int
Tcl_LimitTypeExceeded(interp, type)
int
Tcl_LimitTypeEnabled(interp, type)
void
Tcl_LimitTypeSet(interp, type)
void
Tcl_LimitTypeReset(interp, type)
int
Tcl_LimitGetCommands(interp)
void
Tcl_LimitSetCommands(interp, commandLimit)
void
Tcl_LimitGetTime(interp, timeLimitPtr)
void
Tcl_LimitSetTime(interp, timeLimitPtr)
int
Tcl_LimitGetGranularity(interp, type)
void
Tcl_LimitSetGranularity(interp, type, granularity)
void
Tcl_LimitAddHandler(interp, type, handlerProc, clientData, deleteProc)
void
Tcl_LimitRemoveHandler(interp, type, handlerProc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter that the limit being managed applies to or that will have its limits checked.</dd> 
<dt>int <i>type</i> (in)</dt> 
<dd>The type of limit that the operation refers to. This must be either <b>TCL_LIMIT_COMMANDS</b> or <b>TCL_LIMIT_TIME</b>.</dd> 
<dt>int <i>commandLimit</i> (in)</dt> 
<dd>The maximum number of commands (as reported by <b>info cmdcount</b>) that may be executed in the interpreter.</dd> 
<dt>Tcl_Time <i>*timeLimitPtr</i> (in/out)</dt> 
<dd>A pointer to a structure that will either have the new time limit read from (<b>Tcl_LimitSetTime</b>) or the current time limit written to (<b>Tcl_LimitGetTime</b>).</dd> 
<dt>int <i>granularity</i> (in)</dt> 
<dd>Divisor that indicates how often a particular limit should really be checked. Must be at least 1.</dd> 
<dt>Tcl_LimitHandlerProc <i>*handlerProc</i> (in)</dt> 
<dd>Function to call when a particular limit is exceeded. If the <i>handlerProc</i> removes or raises the limit during its processing, the limited interpreter will be permitted to continue to process after the handler returns. Many handlers may be attached to the same interpreter limit; their order of execution is not defined, and they must be identified by <i>handlerProc</i> and <i>clientData</i> when they are deleted.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary pointer-sized word used to pass some context to the <i>handlerProc</i> function.</dd> 
<dt>Tcl_LimitHandlerDeleteProc <i>*deleteProc</i> (in)</dt> 
<dd>Function to call whenever a handler is deleted. May be NULL if the <i>clientData</i> requires no deletion.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Tcl's interpreter resource limit subsystem allows for close control over how much computation time a script may use, and is useful for cases where a program is divided into multiple pieces where some parts are more trusted than others (e.g. web application servers).</p>
<p>Every interpreter may have a limit on the wall-time for execution, and a limit on the number of commands that the interpreter may execute. Since checking of these limits is potentially expensive (especially the time limit), each limit also has a checking granularity, which is a divisor for an internal count of the number of points in the core where a check may be performed (which is immediately before executing a command and at an unspecified frequency between running commands, which can happen in empty-bodied <b>while</b> loops).</p>
<p>The final component of the limit engine is a callback scheme which allows for notifications of when a limit has been exceeded. These callbacks can just provide logging, or may allocate more resources to the interpreter to permit it to continue processing longer.</p>
<p>When a limit is exceeded (and the callbacks have run; the order of execution of the callbacks is unspecified) execution in the limited interpreter is stopped by raising an error and setting a flag that prevents the <b>catch</b> command in that interpreter from trapping that error. It is up to the context that started execution in that interpreter (typically the main interpreter) to handle the error.</p> <h2>LIMIT CHECKING API</h2>
<p>To check the resource limits for an interpreter, call <b>Tcl_LimitCheck</b>, which returns <b>TCL_OK</b> if the limit was not exceeded (after processing callbacks) and <b>TCL_ERROR</b> if the limit was exceeded (in which case an error message is also placed in the interpreter result). That function should only be called when <b>Tcl_LimitReady</b> returns non-zero so that granularity policy is enforced. This API is designed to be similar in usage to <b>Tcl_AsyncReady</b> and <b>Tcl_AsyncInvoke</b>.</p>
<p>When writing code that may behave like <b>catch</b> in respect of errors, you should only trap an error if <b>Tcl_LimitExceeded</b> returns zero. If it returns non-zero, the interpreter is in a limit-exceeded state and errors should be allowed to propagate to the calling context. You can also check whether a particular type of limit has been exceeded using <b>Tcl_LimitTypeExceeded</b>.</p> <h2>LIMIT CONFIGURATION</h2>
<p>To check whether a limit has been set (but not whether it has actually been exceeded) on an interpreter, call <b>Tcl_LimitTypeEnabled</b> with the type of limit you want to check. To enable a particular limit call <b>Tcl_LimitTypeSet</b>, and to disable a limit call <b>Tcl_LimitTypeReset</b>.</p>
<p>The level of a command limit may be set using <b>Tcl_LimitSetCommands</b>, and retrieved using <b>Tcl_LimitGetCommands</b>. Similarly for a time limit with <b>Tcl_LimitSetTime</b> and <b>Tcl_LimitGetTime</b> respectively, but with that API the time limit is copied from and to the Tcl_Time structure that the <i>timeLimitPtr</i> argument points to.</p>
<p>The checking granularity for a particular limit may be set using <b>Tcl_LimitSetGranularity</b> and retrieved using <b>Tcl_LimitGetGranularity</b>. Note that granularities must always be positive.</p> <h3>LIMIT CALLBACKS</h3>
<p>To add a handler callback to be invoked when a limit is exceeded, call <b>Tcl_LimitAddHandler</b>. The <i>handlerProc</i> argument describes the function that will actually be called; it should have the following prototype:</p>
 <pre>typedef void <b>Tcl_LimitHandlerProc</b>(
        ClientData <i>clientData</i>,
        Tcl_Interp *<i>interp</i>);</pre> <p>The <i>clientData</i> argument to the handler will be whatever is passed to the <i>clientData</i> argument to <b>Tcl_LimitAddHandler</b>, and the <i>interp</i> is the interpreter that had its limit exceeded.</p>
<p>The <i>deleteProc</i> argument to <b>Tcl_LimitAddHandler</b> is a function to call to delete the <i>clientData</i> value. It may be <b>TCL_STATIC</b> or NULL if no deletion action is necessary, or <b>TCL_DYNAMIC</b> if all that is necessary is to free the structure with <b>Tcl_Free</b>. Otherwise, it should refer to a function with the following prototype:</p>
 <pre>typedef void <b>Tcl_LimitHandlerDeleteProc</b>(
        ClientData <i>clientData</i>);</pre> <p>A limit handler may be deleted using <b>Tcl_LimitRemoveHandler</b>; the handler removed will be the first one found (out of the handlers added with <b>Tcl_LimitAddHandler</b>) with exactly matching <i>type</i>, <i>handlerProc</i> and <i>clientData</i> arguments. This function always invokes the <i>deleteProc</i> on the <i>clientData</i> (unless the <i>deleteProc</i> was NULL or <b>TCL_STATIC</b>).</p> <h2>KEYWORDS</h2>
<p>interpreter, resource, limit, commands, time, callback</p>
