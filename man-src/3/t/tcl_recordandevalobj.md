---
title: "tcl_recordandevalobj(3)"
name: "tcl_recordandevalobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_recordandevalobj/"
description: "Tcl_RecordAndEvalObj – save command on history list before evaluating"
---

<p>Tcl_RecordAndEvalObj – save command on history list before evaluating</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_RecordAndEvalObj(interp, cmdPtr, flags)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter in which to evaluate command.</dd> 
<dt>Tcl_Obj <i>*cmdPtr</i> (in)</dt> 
<dd>Points to a Tcl value containing a command (or sequence of commands) to execute.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>An OR'ed combination of flag bits. <b>TCL_NO_EVAL</b> means record the command but do not evaluate it. <b>TCL_EVAL_GLOBAL</b> means evaluate the command at global level instead of the current stack level.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_RecordAndEvalObj</b> is invoked to record a command as an event on the history list and then execute it using <b>Tcl_EvalObjEx</b> (or <b>Tcl_GlobalEvalObj</b> if the <b>TCL_EVAL_GLOBAL</b> bit is set in <i>flags</i>). It returns a completion code such as <b>TCL_OK</b> just like <b>Tcl_EvalObjEx</b>, as well as a result value containing additional information (a result value or error message) that can be retrieved using <b>Tcl_GetObjResult</b>. If you do not want the command recorded on the history list then you should invoke <b>Tcl_EvalObjEx</b> instead of <b>Tcl_RecordAndEvalObj</b>. Normally <b>Tcl_RecordAndEvalObj</b> is only called with top-level commands typed by the user, since the purpose of history is to allow the user to re-issue recently invoked commands. If the <i>flags</i> argument contains the <b>TCL_NO_EVAL</b> bit then the command is recorded without being evaluated.</p>
 <h2>SEE ALSO</h2>
<p>Tcl_EvalObjEx, Tcl_GetObjResult</p>
 <h2>KEYWORDS</h2>
<p>command, event, execute, history, interpreter, value, record</p>
