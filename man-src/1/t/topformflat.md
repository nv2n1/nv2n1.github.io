---
title: "topformflat(1)"
name: "topformflat"
section: "1"
letter: "t"
url: "/docs/linux/man/1-topformflat/"
description: "topformflat – flattens code with balanced delimiters"
---

<p>topformflat – flattens code with balanced delimiters</p> <h2>SYNOPSIS</h2>
<pre><code>topformflat [threshold]</code></pre><h2>DESCRIPTION</h2>
<p><b>topformflat</b> is a utility flattens code written in a language with balanced delimiters (such as C), so that all nesting below a specified depth is one one line.</p>
<p>The <i>threshold</i> (default: 0) specifies at what nesting level of braces will line breaks be allowed (or inserted). By starting with 0, you get all top-level forms, one per line (roughly). Increasing the threshold leads to finer-grained structure on each line. The intent is to use the Delta minimizer on each level of granularity.</p> <h2>SEE ALSO</h2>
<p><b>singledelta</b>(1), <b>multidelta</b>(1)</p>
