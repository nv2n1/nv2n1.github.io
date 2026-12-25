---
title: "tcl_commandcomplete(3)"
name: "tcl_commandcomplete"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_commandcomplete/"
description: "Tcl_CommandComplete – Check for unmatched braces in a Tcl command"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CommandComplete - Check for unmatched braces in a Tcl command</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_CommandComplete(cmd)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char <i>*cmd</i> (in)</dt> 
<dd>Command string to test for completeness. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_CommandComplete</b> takes a Tcl command string as argument and determines whether it contains one or more complete commands (i.e. there are no unclosed quotes, braces, brackets, or variable references). If the command string is complete then it returns 1; otherwise it returns 0.</p>
 <h2>KEYWORDS</h2>
<p>complete command, partial command</p>
