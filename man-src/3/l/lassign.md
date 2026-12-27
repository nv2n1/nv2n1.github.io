---
title: "lassign(3)"
name: "lassign"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lassign/"
description: "lassign – Assign list elements to variables"
---

<p>lassign – Assign list elements to variables</p> <h2>SYNOPSIS</h2>
<p>lassign list ?varName ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command treats the value <i>list</i> as a list and assigns successive elements from that list to the variables given by the <i>varName</i> arguments in order. If there are more variable names than list elements, the remaining variables are set to the empty string. If there are more list elements than variables, a list of unassigned elements is returned.</p> <h2>EXAMPLES</h2>
<p>An illustration of how multiple assignment works, and what happens when there are either too few or too many elements.</p>
 <pre><b>lassign</b> {a b c} x y z       ;# Empty return
puts $x                     ;# Prints &quot;a&quot;
puts $y                     ;# Prints &quot;b&quot;
puts $z                     ;# Prints &quot;c&quot;
<b>lassign</b> {d e} x y z         ;# Empty return
puts $x                     ;# Prints &quot;d&quot;
puts $y                     ;# Prints &quot;e&quot;
puts $z                     ;# Prints &quot;&quot;
<b>lassign</b> {f g h i} x y       ;# Returns &quot;h i&quot;
puts $x                     ;# Prints &quot;f&quot;
puts $y                     ;# Prints &quot;g&quot;</pre> <p>The <b>lassign</b> command has other uses. It can be used to create the analogue of the “shift” command in many shell languages like this:</p>
 <pre>set ::argv [<b>lassign</b> $::argv argumentToReadOff]</pre> <h2>SEE ALSO</h2>
<p>lindex(3tcl), list(3tcl), lrange(3tcl), lset(3tcl), set(3tcl)</p> <h2>KEYWORDS</h2>
<p>assign, element, list, multiple, set, variable</p>
