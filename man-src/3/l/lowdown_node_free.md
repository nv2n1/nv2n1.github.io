---
title: "lowdown_node_free(3)"
name: "lowdown_node_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_node_free/"
description: "lowdown_node_free – free a parsed Markdown tree"
---

<p><code>lowdown_node_free</code> – free a parsed Markdown tree</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void
lowdown_node_free(struct lowdown_node *n);</code></pre><h2>DESCRIPTION</h2>
<p>Frees a parsed tree <var>n</var> as created with lowdown_doc_parse(3) or lowdown_diff(3), including all of its descendents. If <var>n</var> is <code>NULL</code>, the function does nothing.</p> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_diff(3), lowdown_doc_new(3)</p>
