---
title: "tcl_createcommand(3)"
name: "tcl_createcommand"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_createcommand/"
description: "Tcl_CreateCommand – implement new commands in C"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CreateCommand - implement new commands in C</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Command
Tcl_CreateCommand(interp, cmdName, proc, clientData, deleteProc)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter in which to create new command.</dd> 
<dt>const char <i>*cmdName</i> (in)</dt> 
<dd>Name of command.</dd> 
<dt>Tcl_CmdProc <i>*proc</i> (in)</dt> 
<dd>Implementation of new command: <i>proc</i> will be called whenever <i>cmdName</i> is invoked as a command.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i> and <i>deleteProc</i>.</dd> 
<dt>Tcl_CmdDeleteProc <i>*deleteProc</i> (in)</dt> 
<dd>Procedure to call before <i>cmdName</i> is deleted from the interpreter; allows for command-specific cleanup. If NULL, then no procedure is called before the command is deleted. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_CreateCommand</b> defines a new command in <i>interp</i> and associates it with procedure <i>proc</i> such that whenever <i>cmdName</i> is invoked as a Tcl command (via a call to <b>Tcl_Eval</b>) the Tcl interpreter will call <i>proc</i> to process the command. It differs from <b>Tcl_CreateObjCommand</b> in that a new string-based command is defined; that is, a command procedure is defined that takes an array of argument strings instead of values. The value-based command procedures registered by <b>Tcl_CreateObjCommand</b> can execute significantly faster than the string-based command procedures defined by <b>Tcl_CreateCommand</b>. This is because they take Tcl values as arguments and those values can retain an internal representation that can be manipulated more efficiently. Also, Tcl's interpreter now uses values internally. In order to invoke a string-based command procedure registered by <b>Tcl_CreateCommand</b>, it must generate and fetch a string representation from each argument value before the call. New commands should be defined using <b>Tcl_CreateObjCommand</b>. We support <b>Tcl_CreateCommand</b> for backwards compatibility.</p>
<p>The procedures <b>Tcl_DeleteCommand</b>, <b>Tcl_GetCommandInfo</b>, and <b>Tcl_SetCommandInfo</b> are used in conjunction with <b>Tcl_CreateCommand</b>.</p>
<p><b>Tcl_CreateCommand</b> will delete an existing command <i>cmdName</i>, if one is already associated with the interpreter. It returns a token that may be used to refer to the command in subsequent calls to <b>Tcl_GetCommandName</b>. If <i>cmdName</i> contains any <b>::</b> namespace qualifiers, then the command is added to the specified namespace; otherwise the command is added to the global namespace. If <b>Tcl_CreateCommand</b> is called for an interpreter that is in the process of being deleted, then it does not create a new command and it returns NULL. <i>Proc</i> should have arguments and result that match the type <b>Tcl_CmdProc</b>:</p>
 <pre>typedef int <b>Tcl_CmdProc</b>(
        ClientData <i>clientData</i>,
        Tcl_Interp *<i>interp</i>,
        int <i>argc</i>,
        const char *<i>argv</i>[]);</pre> <p>When <i>proc</i> is invoked the <i>clientData</i> and <i>interp</i> parameters will be copies of the <i>clientData</i> and <i>interp</i> arguments given to <b>Tcl_CreateCommand</b>. Typically, <i>clientData</i> points to an application-specific data structure that describes what to do when the command procedure is invoked. <i>Argc</i> and <i>argv</i> describe the arguments to the command, <i>argc</i> giving the number of arguments (including the command name) and <i>argv</i> giving the values of the arguments as strings. The <i>argv</i> array will contain <i>argc</i>+1 values; the first <i>argc</i> values point to the argument strings, and the last value is NULL. Note that the argument strings should not be modified as they may point to constant strings or may be shared with other parts of the interpreter.</p>
<p>Note that the argument strings are encoded in normalized UTF-8 since version 8.1 of Tcl.</p>
<p><i>Proc</i> must return an integer code that is expected to be one of <b>TCL_OK</b>, <b>TCL_ERROR</b>, <b>TCL_RETURN</b>, <b>TCL_BREAK</b>, or <b>TCL_CONTINUE</b>. See the Tcl overview man page for details on what these codes mean. Most normal commands will only return <b>TCL_OK</b> or <b>TCL_ERROR</b>. In addition, <i>proc</i> must set the interpreter result; in the case of a <b>TCL_OK</b> return code this gives the result of the command, and in the case of <b>TCL_ERROR</b> it gives an error message. The <b>Tcl_SetResult</b> procedure provides an easy interface for setting the return value; for complete details on how the interpreter result field is managed, see the <b>Tcl_Interp</b> man page. Before invoking a command procedure, <b>Tcl_Eval</b> sets the interpreter result to point to an empty string, so simple commands can return an empty result by doing nothing at all.</p>
<p>The contents of the <i>argv</i> array belong to Tcl and are not guaranteed to persist once <i>proc</i> returns: <i>proc</i> should not modify them, nor should it set the interpreter result to point anywhere within the <i>argv</i> values. Call <b>Tcl_SetResult</b> with status <b>TCL_VOLATILE</b> if you want to return something from the <i>argv</i> array.</p>
<p><i>DeleteProc</i> will be invoked when (if) <i>cmdName</i> is deleted. This can occur through a call to <b>Tcl_DeleteCommand</b> or <b>Tcl_DeleteInterp</b>, or by replacing <i>cmdName</i> in another call to <b>Tcl_CreateCommand</b>. <i>DeleteProc</i> is invoked before the command is deleted, and gives the application an opportunity to release any structures associated with the command. <i>DeleteProc</i> should have arguments and result that match the type <b>Tcl_CmdDeleteProc</b>:</p>
 <pre>typedef void <b>Tcl_CmdDeleteProc</b>(
        ClientData <i>clientData</i>);</pre> <p>The <i>clientData</i> argument will be the same as the <i>clientData</i> argument passed to <b>Tcl_CreateCommand</b>.</p> <h2>SEE ALSO</h2>
<p>Tcl_CreateObjCommand, Tcl_DeleteCommand, Tcl_GetCommandInfo, Tcl_SetCommandInfo, Tcl_GetCommandName, Tcl_SetObjResult</p> <h2>KEYWORDS</h2>
<p>bind, command, create, delete, interpreter, namespace</p>
