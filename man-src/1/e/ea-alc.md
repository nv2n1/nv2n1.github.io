---
title: "ea-alc(1)"
name: "ea-alc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ea-alc/"
description: "alc – ea-utils: Approximate line counts for each file."
---

<p>alc – ea-utils: Approximate line counts for each file.</p> <h2>SYNOPSIS</h2>
<pre><code>alc [-o] &lt;file1&gt; [&lt;file2&gt;] ...</code></pre><h2>DESCRIPTION</h2>
<p>Approximate line counts for each file. Attempts to be somewhat compatible with &quot;wc <b>-l</b>&quot; by default.</p>
<p><b>-o</b>|--only Output line count only for a single file. <b>-w</b>|--window &lt;int&gt; Read &lt;int&gt; bytes from head, mid, and tail. <b>-s</b>|--segs &lt;int&gt; Divide file &amp; window into &lt;int&gt; segments.</p>
