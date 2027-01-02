---
title: "lowdown_latex_new(3)"
name: "lowdown_latex_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_latex_new/"
description: "lowdown_latex_new – allocate a Markdown LaTeX renderer"
---

<p><code>lowdown_latex_new</code> – allocate a Markdown LaTeX renderer</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void *
lowdown_latex_new(const struct lowdown_opts *opts);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates an LaTeX renderer using <var>opts-&gt;flags</var>, or zero if <var>opts</var> is <code>NULL</code>. This field is documented in lowdown(3). The returned pointer may be used with multiple invocations of lowdown_latex_rndr(3) and must be freed with lowdown_latex_free(3).</p>
<p>The bits recognised in <var>opts-&gt;oflags</var> are <code>LOWDOWN_LATEX_NUMBERED</code>, <code>LOWDOWN_SKIP_HTML</code>, and <code>LOWDOWN_STANDALONE</code>.</p> <h2>RETURN VALUES</h2>
<p>Returns a pointer to the renderer or <code>NULL</code> on memory failure. The returned pointer must be freed with lowdown_latex_free(3).</p> <h2>EXAMPLES</h2>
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
<p>lowdown(3), lowdown_latex_free(3), lowdown_latex_rndr(3)</p>
