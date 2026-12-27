---
title: "llength(3)"
name: "llength"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llength/"
description: "llength – Count the number of elements in a list"
---

<p>llength – Count the number of elements in a list</p> <h2>SYNOPSIS</h2>
<p>llength list</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Treats <i>list</i> as a list and returns a decimal string giving the number of elements in it.</p> <h2>EXAMPLES</h2>
<p>The result is the number of elements:</p>
 <pre>% <b>llength</b> {a b c d e}
5
% <b>llength</b> {a b c}
3
% <b>llength</b> {}
0</pre> <p>Elements are not guaranteed to be exactly words in a dictionary sense of course, especially when quoting is used:</p>
 <pre>% <b>llength</b> {a b {c d} e}
4
% <b>llength</b> {a b { } c d e}
6</pre> <p>An empty list is not necessarily an empty string:</p>
 <pre>% set var { }; puts &quot;[string length $var],[<b>llength</b> $var]&quot;
1,0</pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lappend(3tcl), lindex(3tcl), linsert(3tcl), lsearch(3tcl), lset(3tcl), lsort(3tcl), lrange(3tcl), lreplace(3tcl)</p> <h2>KEYWORDS</h2>
<p>element, list, length</p>
