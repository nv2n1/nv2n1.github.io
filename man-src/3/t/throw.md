---
title: "throw(3)"
name: "throw"
section: "3"
letter: "t"
url: "/docs/linux/man/3-throw/"
description: "throw – Generate a machine-readable error"
---

<p>throw – Generate a machine-readable error</p> <h2>SYNOPSIS</h2>
<p>throw type message</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command causes the current evaluation to be unwound with an error. The error created is described by the <i>type</i> and <i>message</i> arguments: <i>type</i> must contain a list of words describing the error in a form that is machine-readable (and which will form the error-code part of the result dictionary), and <i>message</i> should contain text that is intended for display to a human being.</p>
<p>The stack will be unwound until the error is trapped by a suitable <b>catch</b> or <b>try</b> command. If it reaches the event loop without being trapped, it will be reported through the <b>bgerror</b> mechanism. If it reaches the top level of script evaluation in <b>tclsh</b>, it will be printed on the console before, in the non-interactive case, causing an exit (the behavior in other programs will depend on the details of how Tcl is embedded and used).</p>
<p>By convention, the words in the <i>type</i> argument should go from most general to most specific.</p> <h2>EXAMPLES</h2>
<p>The following produces an error that is identical to that produced by <b>expr</b> when trying to divide a value by zero.</p>
 <pre><b>throw</b> {ARITH DIVZERO {divide by zero}} {divide by zero}</pre> <h2>SEE ALSO</h2>
<p>catch(3tcl), error(3tcl), errorCode(3tcl), errorInfo(3tcl), return(3tcl), try(3tcl)</p> <h2>KEYWORDS</h2>
<p>error, exception</p>
