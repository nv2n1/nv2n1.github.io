---
title: "lowdown_html_rndr(3)"
name: "lowdown_html_rndr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_html_rndr/"
description: "lowdown_html_rndr – render Markdown into HTML"
---

<p><code>lowdown_html_rndr</code> – render Markdown into HTML</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
int
lowdown_html_rndr(struct lowdown_buf *out, void *arg, const struct lowdown_node *n);</code></pre><h2>DESCRIPTION</h2>
<p>Renders a node tree <var>n</var> created by lowdown_doc_parse(3) or lowdown_diff(3) using the HTML renderer <var>arg</var> as returned by lowdown_html_new(3). The output is written into <var>out</var>, which must be initialised and freed by the caller.</p>
<p>The output consists of a UTF-8 HTML5 document.</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure to allocate memory, non-zero on success.</p> <h2>EXAMPLES</h2>
<p>The following parses <var>b</var> of length <var>bsz</var> and outputs in HTML format.</p> <pre>struct lowdown_buf *out;
struct lowdown_doc *doc;
struct lowdown_node *n;
void *rndr;

if ((doc = lowdown_doc_new(NULL)) == NULL)
	err(1, NULL);
if ((n = lowdown_doc_parse(doc, NULL, b, bsz, NULL)) == NULL)
	err(1, NULL);
if ((out = lowdown_buf_new(256)) == NULL)
	err(1, NULL);
if ((rndr = lowdown_html_new(NULL)) == NULL)
	err(1, NULL);
if (!lowdown_html_rndr(out, rndr, n))
	err(1, NULL);

fwrite(out-&gt;data, 1, out-&gt;size, stdout);

lowdown_html_free(rndr);
lowdown_buf_free(out);
lowdown_node_free(n);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_html_free(3), lowdown_html_new(3)</p> <h2>STANDARDS</h2>
<p>The referenced HTML5 standard is <a href="https://www.w3.org/TR/html52">HTML5.2</a>. Output is compatible with prior HTML5 standards.</p>
