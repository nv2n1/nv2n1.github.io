---
title: "lowdown_buf_free(3)"
name: "lowdown_buf_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_buf_free/"
description: "lowdown_buf_free – free a dynamic buffer"
---

<p><code>lowdown_buf_free</code> – free a dynamic buffer</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void
lowdown_buf_free(struct lowdown_buf *buf);</code></pre><h2>DESCRIPTION</h2>
<p>Frees a dynamic buffer created with lowdown_buf_new(3). If <var>buf</var> is <code>NULL</code>, the function does nothing.</p> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_buf_new(3)</p>
