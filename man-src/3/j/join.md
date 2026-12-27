---
title: "join(3)"
name: "join"
section: "3"
letter: "j"
url: "/docs/linux/man/3-join/"
description: "join – Create a string by joining together list elements"
---

<p>join – Create a string by joining together list elements</p> <h2>SYNOPSIS</h2>
<p>join list ?joinString?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <i>list</i> argument must be a valid Tcl list. This command returns the string formed by joining all of the elements of <i>list</i> together with <i>joinString</i> separating each adjacent pair of elements. The <i>joinString</i> argument defaults to a space character.</p> <h2>EXAMPLES</h2>
<p>Making a comma-separated list:</p>
 <pre>set data {1 2 3 4 5}
<b>join</b> $data &quot;, &quot;
     <b>→ 1, 2, 3, 4, 5</b></pre> <p>Using <b>join</b> to flatten a list by a single level:</p>
 <pre>set data {1 {2 3} 4 {5 {6 7} 8}}
<b>join</b> $data
     <b>→ 1 2 3 4 5 {6 7} 8</b></pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lappend(3tcl), split(3tcl)</p> <h2>KEYWORDS</h2>
<p>element, join, list, separator</p>
