---
title: "lowdown_term_rndr(3)"
name: "lowdown_term_rndr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_term_rndr/"
description: "lowdown_term_rndr – render Markdown into terminal output"
---

<p><code>lowdown_term_rndr</code> – render Markdown into terminal output</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
int
lowdown_term_rndr(struct lowdown_buf *out, void *arg, const struct lowdown_node *n);</code></pre><h2>DESCRIPTION</h2>
<p>Renders a node tree <var>n</var> created by lowdown_doc_parse(3) or lowdown_diff(3) using the terminal renderer <var>arg</var> as returned by lowdown_term_new(3). The output is written into <var>out</var>, which must be initialised and freed by the caller.</p>
<p>The output consists of UTF-8 encoded characters and ANSI (really ISO/IEC 6429) escape sequences.</p>
<p>The caller is expected to have invoked <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3) to a &quot;UTF-8&quot; character encoding prior to using this function, otherwise UTF-8 sequences will not be properly recognised.</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure to allocate memory, non-zero on success.</p> <h2>EXAMPLES</h2>
<p>The following parses <var>bi</var> of length <var>bsz</var> and outputs in ANSI terminal format.</p> <pre>struct lowdown_buf *out;
struct lowdown_doc *doc;
struct lowdown_node *n;
void *rndr;

if (setlocale(LC_CTYPE, &quot;en_US.UTF-8&quot;) == NULL)
	err(1, NULL);

if ((doc = lowdown_doc_new(NULL)) == NULL)
	err(1, NULL);
if ((n = lowdown_doc_parse(doc, NULL, b, bsz, NULL)) == NULL)
	err(1, NULL);
if ((out = lowdown_buf_new(256)) == NULL)
	err(1, NULL);
if ((rndr = lowdown_term_new(NULL)) == NULL)
	err(1, NULL);
if (!lowdown_term_rndr(out, rndr, n))
	err(1, NULL);

fwrite(out-&gt;data, 1, out-&gt;size, stdout);

lowdown_term_free(rndr);
lowdown_buf_free(out);
lowdown_node_free(n);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_term_free(3), lowdown_term_new(3)</p> <h2>STANDARDS</h2>
<p>ANSI escape codes are described in ISO/IEC 6429, previously ECMA-48.</p>
