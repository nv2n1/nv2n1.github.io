---
title: "lindex(3)"
name: "lindex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lindex/"
description: "lindex – Retrieve an element from a list"
---

<p>lindex – Retrieve an element from a list</p> <h2>SYNOPSIS</h2>
<p>lindex list ?index ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>lindex</b> command accepts a parameter, <i>list</i>, which it treats as a Tcl list. It also accepts zero or more <i>indices</i> into the list. The indices may be presented either consecutively on the command line, or grouped in a Tcl list and presented as a single argument.</p>
<p>If no indices are presented, the command takes the form:</p>
 <pre><b>lindex </b><i>list</i></pre> <p>or</p>
 <pre><b>lindex </b><i>list</i> {}</pre> <p>In this case, the return value of <b>lindex</b> is simply the value of the <i>list</i> parameter.</p>
<p>When presented with a single index, the <b>lindex</b> command treats <i>list</i> as a Tcl list and returns the <i>index</i>'th element from it (0 refers to the first element of the list). In extracting the element, <b>lindex</b> observes the same rules concerning braces and quotes and backslashes as the Tcl command interpreter; however, variable substitution and command substitution do not occur. If <i>index</i> is negative or greater than or equal to the number of elements in <i>value</i>, then an empty string is returned. The interpretation of each simple <i>index</i> value is the same as for the command <b>string index</b>, supporting simple index arithmetic and indices relative to the end of the list.</p>
<p>If additional <i>index</i> arguments are supplied, then each argument is used in turn to select an element from the previous indexing operation, allowing the script to select elements from sublists. The command,</p>
 <pre><b>lindex</b> $a 1 2 3</pre> <p>or</p>
 <pre><b>lindex</b> $a {1 2 3}</pre> <p>is synonymous with</p>
 <pre><b>lindex</b> [<b>lindex</b> [<b>lindex</b> $a 1] 2] 3</pre> <h2>EXAMPLES</h2>
<p>Lists can be indexed into from either end:</p>
 <pre><b>lindex</b> {a b c} 0
      <i>→ a</i>
<b>lindex</b> {a b c} 2
      <i>→ c</i>
<b>lindex</b> {a b c} end
      <i>→ c</i>
<b>lindex</b> {a b c} end-1
      <i>→ b</i></pre> <p>Lists or sequences of indices allow selection into lists of lists:</p>
 <pre><b>lindex</b> {a b c}
      <i>→ a b c</i>
<b>lindex</b> {a b c} {}
      <i>→ a b c</i>
<b>lindex</b> {{a b c} {d e f} {g h i}} 2 1
      <i>→ h</i>
<b>lindex</b> {{a b c} {d e f} {g h i}} {2 1}
      <i>→ h</i>
<b>lindex</b> {{{a b} {c d}} {{e f} {g h}}} 1 1 0
      <i>→ g</i>
<b>lindex</b> {{{a b} {c d}} {{e f} {g h}}} {1 1 0}
      <i>→ g</i></pre> <p>List indices may also perform limited computation, adding or subtracting fixed amounts from other indices:</p>
 <pre>set idx 1
<b>lindex</b> {a b c d e f} $idx+2
      <i>→ d</i>
set idx 3
<b>lindex</b> {a b c d e f} $idx+2
      <i>→ f</i></pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lappend(3tcl), linsert(3tcl), llength(3tcl), lsearch(3tcl), lset(3tcl), lsort(3tcl), lrange(3tcl), lreplace(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>element, index, list</p>
