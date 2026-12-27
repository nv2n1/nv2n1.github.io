---
title: "incr(3)"
name: "incr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-incr/"
description: "incr – Increment the value of a variable"
---

<p>incr – Increment the value of a variable</p> <h2>SYNOPSIS</h2>
<p>incr varName ?increment?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Increments the value stored in the variable whose name is <i>varName</i>. The value of the variable must be an integer. If <i>increment</i> is supplied then its value (which must be an integer) is added to the value of variable <i>varName</i>; otherwise 1 is added to <i>varName</i>. The new value is stored as a decimal string in variable <i>varName</i> and also returned as result.</p>
<p>Starting with the Tcl 8.5 release, the variable <i>varName</i> passed to <b>incr</b> may be unset, and in that case, it will be set to the value <i>increment</i> or to the default increment value of <b>1</b>.</p> <h2>EXAMPLES</h2>
<p>Add one to the contents of the variable <i>x</i>:</p>
 <pre><b>incr</b> x</pre> <p>Add 42 to the contents of the variable <i>x</i>:</p>
 <pre><b>incr</b> x 42</pre> <p>Add the contents of the variable <i>y</i> to the contents of the variable <i>x</i>:</p>
 <pre><b>incr</b> x $y</pre> <p>Add nothing at all to the variable <i>x</i> (often useful for checking whether an argument to a procedure is actually integral and generating an error if it is not):</p>
 <pre><b>incr</b> x 0</pre> <h2>SEE ALSO</h2>
<p>expr(3tcl), set(3tcl)</p> <h2>KEYWORDS</h2>
<p>add, increment, variable, value</p>
