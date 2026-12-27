---
title: "lrange(3)"
name: "lrange"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lrange/"
description: "lrange – Return one or more adjacent elements from a list"
---

<p>lrange – Return one or more adjacent elements from a list</p> <h2>SYNOPSIS</h2>
<p>lrange list first last</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><i>List</i> must be a valid Tcl list. This command will return a new list consisting of elements <i>first</i> through <i>last</i>, inclusive. The index values <i>first</i> and <i>last</i> are interpreted the same as index values for the command <b>string index</b>, supporting simple index arithmetic and indices relative to the end of the list. If <i>first</i> is less than zero, it is treated as if it were zero. If <i>last</i> is greater than or equal to the number of elements in the list, then it is treated as if it were <b>end</b>. If <i>first</i> is greater than <i>last</i> then an empty string is returned. Note: “<b>lrange </b><i>list first first</i>” does not always produce the same result as “<b>lindex </b><i>list first</i>” (although it often does for simple fields that are not enclosed in braces); it does, however, produce exactly the same results as “<b>list [lindex </b><i>list first</i><b>]</b>”</p> <h2>EXAMPLES</h2>
<p>Selecting the first two elements:</p>
 <pre>% <b>lrange</b> {a b c d e} 0 1
a b</pre> <p>Selecting the last three elements:</p>
 <pre>% <b>lrange</b> {a b c d e} end-2 end
c d e</pre> <p>Selecting everything except the first and last element:</p>
 <pre>% <b>lrange</b> {a b c d e} 1 end-1
b c d</pre> <p>Selecting a single element with <b>lrange</b> is not the same as doing so with <b>lindex</b>:</p>
 <pre>% set var {some {elements to} select}
some {elements to} select
% lindex $var 1
elements to
% <b>lrange</b> $var 1 1
{elements to}</pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lappend(3tcl), lindex(3tcl), linsert(3tcl), llength(3tcl), lsearch(3tcl), lset(3tcl), lreplace(3tcl), lsort(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>element, list, range, sublist</p>
