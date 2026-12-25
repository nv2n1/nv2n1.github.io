---
title: "tcl_commandtraceinfo(3)"
name: "tcl_commandtraceinfo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_commandtraceinfo/"
description: "Tcl_CommandTraceInfo, Tcl_TraceCommand, Tcl_UntraceCommand – monitor renames and deletes of a command"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CommandTraceInfo, Tcl_TraceCommand, Tcl_UntraceCommand - monitor renames and deletes of a command</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
ClientData
Tcl_CommandTraceInfo(interp, cmdName, flags, proc, prevClientData)
int
Tcl_TraceCommand(interp, cmdName, flags, proc, clientData)
void
Tcl_UntraceCommand(interp, cmdName, flags, proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter containing the command.</dd> 
<dt>const char <i>*cmdName</i> (in)</dt> 
<dd>Name of command.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>OR'ed collection of the values <b>TCL_TRACE_RENAME</b> and <b>TCL_TRACE_DELETE</b>.</dd> 
<dt>Tcl_CommandTraceProc <i>*proc</i> (in)</dt> 
<dd>Procedure to call when specified operations occur to <i>cmdName</i>.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary argument to pass to <i>proc</i>.</dd> 
<dt>ClientData <i>prevClientData</i> (in)</dt> 
<dd>If non-NULL, gives last value returned by <b>Tcl_CommandTraceInfo</b>, so this call will return information about next trace. If NULL, this call will return information about first trace. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_TraceCommand</b> allows a C procedure to monitor operations performed on a Tcl command, so that the C procedure is invoked whenever the command is renamed or deleted. If the trace is created successfully then <b>Tcl_TraceCommand</b> returns <b>TCL_OK</b>. If an error occurred (e.g. <i>cmdName</i> specifies a non-existent command) then <b>TCL_ERROR</b> is returned and an error message is left in the interpreter's result.</p>
<p>The <i>flags</i> argument to <b>Tcl_TraceCommand</b> indicates when the trace procedure is to be invoked. It consists of an OR'ed combination of any of the following values:</p>
<dl> 
<dt><b>TCL_TRACE_RENAME</b></dt> 
<dd>Invoke <i>proc</i> whenever the command is renamed.</dd> 
<dt><b>TCL_TRACE_DELETE</b></dt> 
<dd>Invoke <i>proc</i> when the command is deleted.</dd>
</dl>
<p>Whenever one of the specified operations occurs to the command, <i>proc</i> will be invoked. It should have arguments and result that match the type <b>Tcl_CommandTraceProc</b>:</p>
 <pre>typedef void <b>Tcl_CommandTraceProc</b>(
        ClientData <i>clientData</i>,
        Tcl_Interp *<i>interp</i>,
        const char *<i>oldName</i>,
        const char *<i>newName</i>,
        int <i>flags</i>);</pre> <p>The <i>clientData</i> and <i>interp</i> parameters will have the same values as those passed to <b>Tcl_TraceCommand</b> when the trace was created. <i>ClientData</i> typically points to an application-specific data structure that describes what to do when <i>proc</i> is invoked. <i>OldName</i> gives the name of the command being renamed, and <i>newName</i> gives the name that the command is being renamed to (or NULL when the command is being deleted.) <i>Flags</i> is an OR'ed combination of bits potentially providing several pieces of information. One of the bits <b>TCL_TRACE_RENAME</b> and <b>TCL_TRACE_DELETE</b> will be set in <i>flags</i> to indicate which operation is being performed on the command. The bit <b>TCL_TRACE_DESTROYED</b> will be set in <i>flags</i> if the trace is about to be destroyed; this information may be useful to <i>proc</i> so that it can clean up its own internal data structures (see the section <b>TCL_TRACE_DESTROYED</b> below for more details). Because the deletion of commands can take place as part of the deletion of the interp that contains them, <i>proc</i> must be careful about checking what the passed in <i>interp</i> value can be called upon to do. The routine <b>Tcl_InterpDeleted</b> is an important tool for this. When <b>Tcl_InterpDeleted</b> returns 1, <i>proc</i> will not be able to invoke any scripts in <i>interp</i>. The function of <i>proc</i> in that circumstance is limited to the cleanup of its own data structures.</p>
<p><b>Tcl_UntraceCommand</b> may be used to remove a trace. If the command specified by <i>interp</i>, <i>cmdName</i>, and <i>flags</i> has a trace set with <i>flags</i>, <i>proc</i>, and <i>clientData</i>, then the corresponding trace is removed. If no such trace exists, then the call to <b>Tcl_UntraceCommand</b> has no effect. The same bits are valid for <i>flags</i> as for calls to <b>Tcl_TraceCommand</b>.</p>
<p><b>Tcl_CommandTraceInfo</b> may be used to retrieve information about traces set on a given command. The return value from <b>Tcl_CommandTraceInfo</b> is the <i>clientData</i> associated with a particular trace. The trace must be on the command specified by the <i>interp</i>, <i>cmdName</i>, and <i>flags</i> arguments (note that currently the flags are ignored; <i>flags</i> should be set to 0 for future compatibility) and its trace procedure must the same as the <i>proc</i> argument. If the <i>prevClientData</i> argument is NULL then the return value corresponds to the first (most recently created) matching trace, or NULL if there are no matching traces. If the <i>prevClientData</i> argument is not NULL, then it should be the return value from a previous call to <b>Tcl_CommandTraceInfo</b>. In this case, the new return value will correspond to the next matching trace after the one whose <i>clientData</i> matches <i>prevClientData</i>, or NULL if no trace matches <i>prevClientData</i> or if there are no more matching traces after it. This mechanism makes it possible to step through all of the traces for a given command that have the same <i>proc</i>.</p> <h2>CALLING COMMANDS DURING TRACES</h2>
<p>During rename traces, the command being renamed is visible with both names simultaneously, and the command still exists during delete traces, unless the interp that contains it is being deleted. However, there is no mechanism for signaling that an error occurred in a trace procedure, so great care should be taken that errors do not get silently lost.</p> <h2>MULTIPLE TRACES</h2>
<p>It is possible for multiple traces to exist on the same command. When this happens, all of the trace procedures will be invoked on each access, in order from most-recently-created to least-recently-created. Attempts to delete the command during a delete trace will fail silently, since the command is already scheduled for deletion anyway. If the command being renamed is renamed by one of its rename traces, that renaming takes precedence over the one that triggered the trace and the collection of traces will not be reexecuted; if several traces rename the command, the last renaming takes precedence.</p> <h2>TCL_TRACE_DESTROYED FLAG</h2>
<p>In a delete callback to <i>proc</i>, the <b>TCL_TRACE_DESTROYED</b> bit is set in <i>flags</i>.</p> <h2>KEYWORDS</h2>
<p>clientData, trace, command</p>
