---
title: "lowdown_buf_new(3)"
name: "lowdown_buf_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_buf_new/"
description: "lowdown_buf_new – allocate a dynamic buffer"
---

<p><code>lowdown_buf_new</code> – allocate a dynamic buffer</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
struct lowdown_buf *
lowdown_buf_new(size_t growsz);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates a dynamic buffer that grows in increments of size <var>growsz</var>, which may not be zero.</p> <h2>RETURN VALUES</h2>
<p>Returns a pointer to a buffer or <code>NULL</code> on memory failure. The pointer must be freed with lowdown_buf_free(3).</p> <h2>SEE ALSO</h2>
<p>lowdown(3)</p>
