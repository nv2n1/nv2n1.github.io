---
title: "lowdown_latex_free(3)"
name: "lowdown_latex_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_latex_free/"
description: "lowdown_latex_free – free a Markdown LaTeX renderer"
---

<p><code>lowdown_latex_free</code> – free a Markdown LaTeX renderer</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void
lowdown_latex_free(void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Frees the LaTeX renderer created with lowdown_latex_new(3). If <var>arg</var> is <code>NULL</code>, the function does nothing.</p> <h2>EXAMPLES</h2>
<p>The following parses <var>b</var> of length <var>bsz</var> and outputs in LaTeX format.</p> <pre>struct lowdown_buf *out;
struct lowdown_doc *doc;
struct lowdown_node *n;
void *rndr;

if ((doc = lowdown_doc_new(NULL)) == NULL)
	err(1, NULL);
if ((n = lowdown_doc_parse(doc, NULL, b, bsz, NULL)) == NULL)
	err(1, NULL);
if ((out = lowdown_buf_new(256)) == NULL)
	err(1, NULL);
if ((rndr = lowdown_latex_new(NULL)) == NULL)
	err(1, NULL);
if (!lowdown_latex_rndr(out, rndr, n))
	err(1, NULL);

fwrite(out-&gt;data, 1, out-&gt;size, stdout);

lowdown_latex_free(rndr);
lowdown_buf_free(out);
lowdown_node_free(n);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_latex_new(3)</p>
