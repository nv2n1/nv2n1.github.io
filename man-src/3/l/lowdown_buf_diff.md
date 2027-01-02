---
title: "lowdown_buf_diff(3)"
name: "lowdown_buf_diff"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_buf_diff/"
description: "lowdown_buf – parse and diff Markdown buffers into formatted output"
---

<p><code>lowdown_buf</code> – parse and diff Markdown buffers into formatted output</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
int
lowdown_buf_diff(const struct lowdown_opts *opts, const char *new, size_t newsz, const char *old, size_t oldsz, char **ret, size_t *retsz);</code></pre><h2>DESCRIPTION</h2>
<p>Parses lowdown(5) buffers <var>new</var> of size <var>newsz</var> and <var>old</var> of size <var>oldsz</var> and produces an edit script in <var>ret</var> of size <var>retsz</var> according to configurations <var>opts</var>. The script defines differences from <var>old</var> to <var>new</var>. The output format is specified by <var>opts-&gt;type</var>.</p>
<p>The caller is responsible for freeing <var>ret</var>.</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure, non-zero on success. Failure occurs from memory exhaustion.</p> <h2>SEE ALSO</h2>
<p>lowdown(3)</p>
