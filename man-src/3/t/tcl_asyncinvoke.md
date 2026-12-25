---
title: "tcl_asyncinvoke(3)"
name: "tcl_asyncinvoke"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_asyncinvoke/"
description: "Tcl_AsyncCreate, Tcl_AsyncMark, Tcl_AsyncInvoke, Tcl_AsyncDelete, Tcl_AsyncReady – handle asynchronous events"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_AsyncCreate, Tcl_AsyncMark, Tcl_AsyncInvoke, Tcl_AsyncDelete, Tcl_AsyncReady - handle asynchronous events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_AsyncHandler
Tcl_AsyncCreate(proc, clientData)
void
Tcl_AsyncMark(async)
int
Tcl_AsyncInvoke(interp, code)
void
Tcl_AsyncDelete(async)
int
Tcl_AsyncReady()</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_AsyncProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke to handle an asynchronous event.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>One-word value to pass to <i>proc</i>.</dd> 
<dt>Tcl_AsyncHandler <i>async</i> (in)</dt> 
<dd>Token for asynchronous event handler.</dd> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter in which command was being evaluated when handler was invoked, or NULL if handler was invoked when there was no interpreter active.</dd> 
<dt>int <i>code</i> (in)</dt> 
<dd>Completion code from command that just completed in <i>interp</i>, or 0 if <i>interp</i> is NULL. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures provide a safe mechanism for dealing with asynchronous events such as signals. If an event such as a signal occurs while a Tcl script is being evaluated then it is not safe to take any substantive action to process the event. For example, it is not safe to evaluate a Tcl script since the interpreter may already be in the middle of evaluating a script; it may not even be safe to allocate memory, since a memory allocation could have been in progress when the event occurred. The only safe approach is to set a flag indicating that the event occurred, then handle the event later when the world has returned to a clean state, such as after the current Tcl command completes.</p>
<p><b>Tcl_AsyncCreate</b>, <b>Tcl_AsyncDelete</b>, and <b>Tcl_AsyncReady</b> are thread sensitive. They access and/or set a thread-specific data structure in the event of a core built with <i>--enable-threads</i>. The token created by <b>Tcl_AsyncCreate</b> contains the needed thread information it was called from so that calling <b>Tcl_AsyncMark</b>(<i>token</i>) will only yield the origin thread into the asynchronous handler.</p>
<p><b>Tcl_AsyncCreate</b> creates an asynchronous handler and returns a token for it. The asynchronous handler must be created before any occurrences of the asynchronous event that it is intended to handle (it is not safe to create a handler at the time of an event). When an asynchronous event occurs the code that detects the event (such as a signal handler) should call <b>Tcl_AsyncMark</b> with the token for the handler. <b>Tcl_AsyncMark</b> will mark the handler as ready to execute, but it will not invoke the handler immediately. Tcl will call the <i>proc</i> associated with the handler later, when the world is in a safe state, and <i>proc</i> can then carry out the actions associated with the asynchronous event. <i>Proc</i> should have arguments and result that match the type <b>Tcl_AsyncProc</b>:</p>
 <pre>typedef int <b>Tcl_AsyncProc</b>(
        ClientData <i>clientData</i>,
        Tcl_Interp *<i>interp</i>,
        int <i>code</i>);</pre> <p>The <i>clientData</i> will be the same as the <i>clientData</i> argument passed to <b>Tcl_AsyncCreate</b> when the handler was created. If <i>proc</i> is invoked just after a command has completed execution in an interpreter, then <i>interp</i> will identify the interpreter in which the command was evaluated and <i>code</i> will be the completion code returned by that command. The command's result will be present in the interpreter's result. When <i>proc</i> returns, whatever it leaves in the interpreter's result will be returned as the result of the command and the integer value returned by <i>proc</i> will be used as the new completion code for the command.</p>
<p>It is also possible for <i>proc</i> to be invoked when no interpreter is active. This can happen, for example, if an asynchronous event occurs while the application is waiting for interactive input or an X event. In this case <i>interp</i> will be NULL and <i>code</i> will be 0, and the return value from <i>proc</i> will be ignored.</p>
<p>The procedure <b>Tcl_AsyncInvoke</b> is called to invoke all of the handlers that are ready. The procedure <b>Tcl_AsyncReady</b> will return non-zero whenever any asynchronous handlers are ready; it can be checked to avoid calls to <b>Tcl_AsyncInvoke</b> when there are no ready handlers. Tcl calls <b>Tcl_AsyncReady</b> after each command is evaluated and calls <b>Tcl_AsyncInvoke</b> if needed. Applications may also call <b>Tcl_AsyncInvoke</b> at interesting times for that application. For example, Tcl's event handler calls <b>Tcl_AsyncReady</b> after each event and calls <b>Tcl_AsyncInvoke</b> if needed. The <i>interp</i> and <i>code</i> arguments to <b>Tcl_AsyncInvoke</b> have the same meaning as for <i>proc</i>: they identify the active interpreter, if any, and the completion code from the command that just completed.</p>
<p><b>Tcl_AsyncDelete</b> removes an asynchronous handler so that its <i>proc</i> will never be invoked again. A handler can be deleted even when ready, and it will still not be invoked.</p>
<p>If multiple handlers become active at the same time, the handlers are invoked in the order they were created (oldest handler first). The <i>code</i> and the interpreter's result for later handlers reflect the values returned by earlier handlers, so that the most recently created handler has last say about the interpreter's result and completion code. If new handlers become ready while handlers are executing, <b>Tcl_AsyncInvoke</b> will invoke them all; at each point it invokes the highest-priority (oldest) ready handler, repeating this over and over until there are no longer any ready handlers.</p> <h2>WARNING</h2>
<p>It is almost always a bad idea for an asynchronous event handler to modify the interpreter's result or return a code different from its <i>code</i> argument. This sort of behavior can disrupt the execution of scripts in subtle ways and result in bugs that are extremely difficult to track down. If an asynchronous event handler needs to evaluate Tcl scripts then it should first save the interpreter's state by calling <b>Tcl_SaveInterpState</b>, passing in the <i>code</i> argument. When the asynchronous handler is finished it should restore the interpreter's state by calling <b>Tcl_RestoreInterpState</b>, and then returning the <i>code</i> argument.</p>
 <h2>KEYWORDS</h2>
<p>asynchronous event, handler, signal, Tcl_SaveInterpState, thread</p>
