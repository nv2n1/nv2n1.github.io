---
title: "idebug(3)"
name: "idebug"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idebug/"
description: "idebug – Interactive debugging environment in TkCon"
---

<p>idebug – Interactive debugging environment in TkCon</p> <h2>SYNOPSIS</h2>
<p>idebug body ?level?</p><p>idebug break ?id?</p><p>idebug {echo ?id?} ?args?</p><p>idebug id ?id?</p><p>idebug off</p><p>idebug on ?id?</p><p>idebug {puts ?id?} args</p><p>idebug show type ?level? ?VERBOSE?</p><p>idebug trace ?level?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The idebug command provides an interactive debugging environment for procedures via TkCon. You can place idebug break commands into your procedure to create breakpoints. It will pop up the TkCon console and put you into a &quot;debugging&quot; mode. The <i>body</i>, <i>show</i> &amp; <i>trace</i> methods are intended for internal use only. This procedure works for minimal debugging sessions. Comments are encouraged.</p>
<dl> 
<dt><b>idebug</b> <i>body</i> ?<i>level</i>?</dt> 
<dd>Prints out the body of the command (if it is a procedure) at the specified level. level defaults to the current level.</dd> 
<dt><b>idebug</b> <i>break</i> ?<i>id</i>?</dt> 
<dd>Creates a breakpoint within a procedure. This will only trigger if idebug is on and the <i>id</i> matches the pattern. If so, TkCon will pop to the front with the prompt changed to an idebug prompt. You are given the basic ability to observe the call stack an query/set variables or execute Tcl commands at any level. A separate history is maintained in debugging mode. To see the special commands available at the debug prompt, type ? and hit return.</dd> 
<dt><b>idebug</b> {<i></i><i>echo</i> ?<i>id</i>?} ?<i>args</i>?</dt> 
<dd>Behaves just like <b>echo</b>, but only triggers when idebug is on. You can specify an optional <i>id</i> to further restrict triggering. If no id is specified, it defaults to the name of the command in which the call was made.</dd> 
<dt><b>idebug</b> <i>id</i> ?<i>id</i>?</dt> 
<dd>Query or set the idebug id. This id is used by other idebug methods to determine if they should trigger or not. The idebug id can be a glob pattern and defaults to *.</dd> 
<dt><b>idebug</b> <i>off</i></dt> 
<dd>Turns idebug off.</dd> 
<dt><b>idebug</b> <i>on</i> ?<i>id</i>?</dt> 
<dd>Turns idebug on. If <i>id</i> is specified, it sets the id to it.</dd> 
<dt><b>idebug</b> {<i></i><i>puts</i> ?<i>id</i>?} <i>args</i></dt> 
<dd>Behaves just like <b>puts</b>, but only triggers when idebug is on. You can specify an optional <i>id</i> to further restrict triggering. If no id is specified, it defaults to the name of the command in which the call was made.</dd> 
<dt><b>idebug</b> <i>show</i> <i>type</i> ?<i>level</i>? ?<i>VERBOSE</i>?</dt> 
<dd>type must be one of vars, locals or globals. This method will output the variables/locals/globals present in a particular level. If <i>VERBOSE</i> is added, then it actually <b>dump</b>s out the values as well. level defaults to the level in which this method was called.</dd> 
<dt><b>idebug</b> <i>trace</i> ?<i>level</i>?</dt> 
<dd>Prints out the stack trace from the specified level up to the top level. level defaults to the current level.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dump</b>(3tk), <b>observe</b>(3tk), <b>tkcon</b>(1), <b>tkcon</b>(3tk), <b>tkconrc</b>(5)</p> <h2>KEYWORDS</h2>
<p>Tk, console, debug</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jeffrey Hobbs &lt;jeff at hobbs.org&gt;
</pre>
