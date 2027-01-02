---
title: "lowdown_metaq_free(3)"
name: "lowdown_metaq_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_metaq_free/"
description: "lowdown_metaq_free – free rendered metadata key-value pairs"
---

<p><code>lowdown_metaq_free</code> – free rendered metadata key-value pairs</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void
lowdown_metaq_free(struct lowdown_metaq *q);</code></pre><h2>DESCRIPTION</h2>
<p>Frees rendered metadata <var>q</var> as created by lowdown_buf(3), lowdown_buf_diff(3), lowdown_file(3), lowdown_file_diff(3), or the low-level rendering functions.</p>
<p>If <var>q</var> is <code>NULL</code>, the function does nothing.</p> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_doc_new(3)</p>
