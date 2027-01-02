---
title: "lowdown_doc_free(3)"
name: "lowdown_doc_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_doc_free/"
description: "lowdown_doc_free – free a Markdown parser instance"
---

<p><code>lowdown_doc_free</code> – free a Markdown parser instance</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void
lowdown_doc_free(struct lowdown_doc *doc);</code></pre><h2>DESCRIPTION</h2>
<p>Frees a parser created with lowdown_doc_new(3). If <var>doc</var> is <code>NULL</code>, the function does nothing.</p> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_doc_new(3)</p>
