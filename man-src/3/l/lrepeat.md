---
title: "lrepeat(3)"
name: "lrepeat"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lrepeat/"
description: "lrepeat – Build a list by repeating elements"
---

<p>lrepeat – Build a list by repeating elements</p> <h2>SYNOPSIS</h2>
<p>lrepeat count ?element ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>lrepeat</b> command creates a list of size <i>count * number of</i> <i>elements</i> by repeating <i>count</i> times the sequence of elements <i>element ...</i>. <i>count</i> must be a non-negative integer, <i>element</i> can be any Tcl value. Note that <b>lrepeat 1 element ...</b> is identical to <b>list element ...</b>.</p> <h2>EXAMPLES</h2> <pre><b>lrepeat</b> 3 a
      <i>→ a a a</i>
<b>lrepeat</b> 3 [<b>lrepeat</b> 3 0]
      <i>→ {0 0 0} {0 0 0} {0 0 0}</i>
<b>lrepeat</b> 3 a b c
      <i>→ a b c a b c a b c</i>
<b>lrepeat</b> 3 [<b>lrepeat</b> 2 a] b c
      <i>→ {a a} b c {a a} b c {a a} b c</i></pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lappend(3tcl), linsert(3tcl), llength(3tcl), lset(3tcl)</p>
 <h2>KEYWORDS</h2>
<p>element, index, list</p>
