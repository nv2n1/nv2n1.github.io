---
title: "lreverse(3)"
name: "lreverse"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lreverse/"
description: "lreverse – Reverse the order of a list"
---

<p>lreverse – Reverse the order of a list</p> <h2>SYNOPSIS</h2>
<p>lreverse list</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>lreverse</b> command returns a list that has the same elements as its input list, <i>list</i>, except with the elements in the reverse order.</p> <h2>EXAMPLES</h2> <pre><b>lreverse</b> {a a b c}
      <i>→ c b a a</i>
<b>lreverse</b> {a b {c d} e f}
      <i>→ f e {c d} b a</i></pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lsearch(3tcl), lsort(3tcl)</p>
 <h2>KEYWORDS</h2>
<p>element, list, reverse</p>
