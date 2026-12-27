---
title: "set(3)"
name: "set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set/"
description: "set – Read and write variables"
---

<p>set – Read and write variables</p> <h2>SYNOPSIS</h2>
<p>set varName ?value?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Returns the value of variable <i>varName</i>. If <i>value</i> is specified, then set the value of <i>varName</i> to <i>value</i>, creating a new variable if one does not already exist, and return its value. If <i>varName</i> contains an open parenthesis and ends with a close parenthesis, then it refers to an array element: the characters before the first open parenthesis are the name of the array, and the characters between the parentheses are the index within the array. Otherwise <i>varName</i> refers to a scalar variable.</p>
<p>If <i>varName</i> includes namespace qualifiers (in the array name if it refers to an array element), or if <i>varName</i> is unqualified (does not include the names of any containing namespaces) but no procedure is active, <i>varName</i> refers to a namespace variable resolved according to the rules described under <b>NAME RESOLUTION</b> in the <b>namespace</b> manual page.</p>
<p>If a procedure is active and <i>varName</i> is unqualified, then <i>varName</i> refers to a parameter or local variable of the procedure, unless <i>varName</i> was declared to resolve differently through one of the <b>global</b>, <b>variable</b> or <b>upvar</b> commands.</p> <h2>EXAMPLES</h2>
<p>Store a random number in the variable <i>r</i>:</p>
 <pre><b>set</b> r [expr {rand()}]</pre> <p>Store a short message in an array element:</p>
 <pre><b>set</b> anAry(msg) &quot;Hello, World!&quot;</pre> <p>Store a short message in an array element specified by a variable:</p>
 <pre><b>set</b> elemName &quot;msg&quot;
<b>set</b> anAry($elemName) &quot;Hello, World!&quot;</pre> <p>Copy a value into the variable <i>out</i> from a variable whose name is stored in the <i>vbl</i> (note that it is often easier to use arrays in practice instead of doing double-dereferencing):</p>
 <pre><b>set</b> in0 &quot;small random&quot;
<b>set</b> in1 &quot;large random&quot;
<b>set</b> vbl in[expr {rand() &gt;= 0.5}]
<b>set</b> out [<b>set</b> $vbl]</pre> <h2>SEE ALSO</h2>
<p>expr(3tcl), global(3tcl), namespace(3tcl), proc(3tcl), trace(3tcl), unset(3tcl), upvar(3tcl), variable(3tcl)</p> <h2>KEYWORDS</h2>
<p>read, write, variable</p>
