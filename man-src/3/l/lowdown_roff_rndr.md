---
title: "lowdown_roff_rndr(3)"
name: "lowdown_roff_rndr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_roff_rndr/"
description: "lowdown_roff_rndr – render Markdown into roff"
---

<p><code>lowdown_roff_rndr</code> – render Markdown into roff</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
int
lowdown_roff_rndr(struct lowdown_buf *out, void *arg, const struct lowdown_node *n);</code></pre><h2>DESCRIPTION</h2>
<p>Renders a node tree <var>n</var> created by lowdown_doc_parse(3) or lowdown_diff(3) using the roff renderer <var>arg</var> as returned by lowdown_roff_new(3). The output is written into <var>out</var>, which must be initialised and freed by the caller.</p>
<p>The output consists of roff output using the <var>ms</var>, <var>mdoc</var>, or <var>man</var> macro packages.</p>
<p>This function used to be called <code>lowdown_nroff_rndr</code>().</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure to allocate memory, non-zero on success.</p> <h2>EXAMPLES</h2>
<p>The following parses <var>b</var> of length <var>bsz</var> and outputs in <a href="/docs/linux/man/7-groff_ms/">groff_ms</a>(7) format.</p> <pre>struct lowdown_buf *out;
struct lowdown_doc *doc;
struct lowdown_node *n;
void *rndr;

if ((doc = lowdown_doc_new(NULL)) == NULL)
	err(1, NULL);
if ((n = lowdown_doc_parse(doc, NULL, b, bsz, NULL)) == NULL)
	err(1, NULL);
if ((out = lowdown_buf_new(256)) == NULL)
	err(1, NULL);
if ((rndr = lowdown_roff_new(NULL)) == NULL)
	err(1, NULL);
if (!lowdown_roff_rndr(out, rndr, n))
	err(1, NULL);

fwrite(out-&gt;data, 1, out-&gt;size, stdout);

lowdown_roff_free(rndr);
lowdown_buf_free(out);
lowdown_node_free(n);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_roff_free(3), lowdown_roff_new(3)</p>
<p>This uses both the original troff <var>man</var> macros for Version 7 AT&amp;T UNIX, defined in <a href="/docs/linux/man/7-man/">man</a>(7), and the <var>man-ext</var> groff extensions. Both are implemented in mandoc.</p>
<p>The <var>mdoc</var> macros are defined in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7).</p>
<p>The troff <var>ms</var> macros are defined in <a href="/docs/linux/man/7-groff_ms/">groff_ms</a>(7), with the <var>mspdf</var> groff extensions described in &quot;Portable Document Format Publishing with GNU Troff&quot; by Keith Marshall. Neither are implemented in mandoc.</p>
