---
title: "lowdown_tree_rndr(3)"
name: "lowdown_tree_rndr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_tree_rndr/"
description: "lowdown_tree_rndr – render Markdown into debugging output"
---

<p><code>lowdown_tree_rndr</code> – render Markdown into debugging output</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
int
lowdown_tree_rndr(struct lowdown_buf *out, const struct lowdown_node *n, const struct lowdown_opts *opts);</code></pre><h2>DESCRIPTION</h2>
<p>Renders a node tree <var>n</var> created by lowdown_doc_parse(3) or lowdown_diff(3). The output is written into <var>out</var>, which must be initialised and freed by the caller.</p>
<p>The output consists of an UTF-8 tree. The format is not standardised and subject to change.</p>
<p>Unlike other renderers, <code>lowdown_tree_rndr</code>() accepts no options and thus has no context.</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure to allocate memory, non-zero on success.</p> <h2>EXAMPLES</h2>
<p>The following parses <var>b</var> of length <var>bsz</var> and outputs the parse tree.</p> <pre>struct lowdown_buf *out;
struct lowdown_doc *doc;
struct lowdown_node *n;
void *rndr;

if ((doc = lowdown_doc_new(NULL)) == NULL)
	err(1, NULL);
if ((n = lowdown_doc_parse(doc, NULL, b, bsz, NULL)) == NULL)
	err(1, NULL);
if ((out = lowdown_buf_new(256)) == NULL)
	err(1, NULL);
if (!lowdown_tree_rndr(out, n))
	err(1, NULL);

fwrite(out-&gt;data, 1, out-&gt;size, stdout);

lowdown_buf_free(out);
lowdown_node_free(n);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3)</p>
