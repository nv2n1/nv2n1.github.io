---
title: "lowdown_latex_rndr(3)"
name: "lowdown_latex_rndr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_latex_rndr/"
description: "lowdown_latex_rndr – render Markdown into LaTeX"
---

<p><code>lowdown_latex_rndr</code> – render Markdown into LaTeX</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
int
lowdown_latex_rndr(struct lowdown_buf *out, void *arg, const struct lowdown_node *n);</code></pre><h2>DESCRIPTION</h2>
<p>Renders a node tree <var>n</var> created by lowdown_doc_parse(3) or lowdown_diff(3) using the LaTeX renderer <var>arg</var> as returned by lowdown_latex_new(3). The output is written into <var>out</var>, which must be initialised and freed by the caller.</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure to allocate memory, non-zero on success.</p> <h2>EXAMPLES</h2>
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
<p>lowdown(3), lowdown_latex_free(3), lowdown_latex_new(3)</p>
