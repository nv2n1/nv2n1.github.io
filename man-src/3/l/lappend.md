---
title: "lappend(3)"
name: "lappend"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lappend/"
description: "lappend – Append list elements onto a variable"
---

<p>lappend – Append list elements onto a variable</p> <h2>SYNOPSIS</h2>
<p>lappend varName ?value value value ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command treats the variable given by <i>varName</i> as a list and appends each of the <i>value</i> arguments to that list as a separate element, with spaces between elements. If <i>varName</i> does not exist, it is created as a list with elements given by the <i>value</i> arguments. <b>Lappend</b> is similar to <b>append</b> except that the <i>value</i>s are appended as list elements rather than raw text. This command provides a relatively efficient way to build up large lists. For example, “<b>lappend a $b</b>” is much more efficient than “<b>set a [concat $a [list $b]]</b>” when <b>$a</b> is long.</p> <h2>EXAMPLE</h2>
<p>Using <b>lappend</b> to build up a list of numbers.</p>
 <pre>% set var 1
1
% <b>lappend</b> var 2
1 2
% <b>lappend</b> var 3 4 5
1 2 3 4 5</pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lindex(3tcl), linsert(3tcl), llength(3tcl), lset(3tcl), lsort(3tcl), lrange(3tcl)</p> <h2>KEYWORDS</h2>
<p>append, element, list, variable</p>
