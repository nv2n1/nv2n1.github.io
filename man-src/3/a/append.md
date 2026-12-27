---
title: "append(3)"
name: "append"
section: "3"
letter: "a"
url: "/docs/linux/man/3-append/"
description: "append – Append to variable"
---

<p>append – Append to variable</p> <h2>SYNOPSIS</h2>
<p>append varName ?value value value ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Append all of the <i>value</i> arguments to the current value of variable <i>varName</i>. If <i>varName</i> does not exist, it is given a value equal to the concatenation of all the <i>value</i> arguments. The result of this command is the new value stored in variable <i>varName</i>. This command provides an efficient way to build up long variables incrementally. For example, “<b>append a $b</b>” is much more efficient than “<b>set a $a$b</b>” if <b>$a</b> is long.</p> <h2>EXAMPLE</h2>
<p>Building a string of comma-separated numbers piecemeal using a loop.</p>
 <pre>set var 0
for {set i 1} {$i&lt;=10} {incr i} {
    <b>append</b> var &quot;,&quot; $i
}
puts $var
# Prints 0,1,2,3,4,5,6,7,8,9,10</pre> <h2>SEE ALSO</h2>
<p>concat(3tcl), lappend(3tcl)</p> <h2>KEYWORDS</h2>
<p>append, variable</p>
