---
title: "tcl_recordandeval(3)"
name: "tcl_recordandeval"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_recordandeval/"
description: "Tcl_RecordAndEval – save command on history list before evaluating"
---

<p>Tcl_RecordAndEval – save command on history list before evaluating</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_RecordAndEval(interp, cmd, flags)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Tcl interpreter in which to evaluate command.</dd> 
<dt>const char <i>*cmd</i> (in)</dt> 
<dd>Command (or sequence of commands) to execute.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>An OR'ed combination of flag bits. <b>TCL_NO_EVAL</b> means record the command but do not evaluate it. <b>TCL_EVAL_GLOBAL</b> means evaluate the command at global level instead of the current stack level.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_RecordAndEval</b> is invoked to record a command as an event on the history list and then execute it using <b>Tcl_Eval</b> (or <b>Tcl_GlobalEval</b> if the <b>TCL_EVAL_GLOBAL</b> bit is set in <i>flags</i>). It returns a completion code such as <b>TCL_OK</b> just like <b>Tcl_Eval</b> and it leaves information in the interpreter's result. If you do not want the command recorded on the history list then you should invoke <b>Tcl_Eval</b> instead of <b>Tcl_RecordAndEval</b>. Normally <b>Tcl_RecordAndEval</b> is only called with top-level commands typed by the user, since the purpose of history is to allow the user to re-issue recently-invoked commands. If the <i>flags</i> argument contains the <b>TCL_NO_EVAL</b> bit then the command is recorded without being evaluated.</p>
<p>Note that <b>Tcl_RecordAndEval</b> has been largely replaced by the value-based procedure <b>Tcl_RecordAndEvalObj</b>. That value-based procedure records and optionally executes a command held in a Tcl value instead of a string.</p>
 <h2>SEE ALSO</h2>
<p>Tcl_RecordAndEvalObj</p>
 <h2>KEYWORDS</h2>
<p>command, event, execute, history, interpreter, record</p>
