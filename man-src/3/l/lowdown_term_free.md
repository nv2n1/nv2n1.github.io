---
title: "lowdown_term_free(3)"
name: "lowdown_term_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_term_free/"
description: "lowdown_term_free – free an Markdown terminal renderer"
---

<p><code>lowdown_term_free</code> – free an Markdown terminal renderer</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void
lowdown_term_free(void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Frees the terminal renderer created with lowdown_term_new(3). If <var>arg</var> is <code>NULL</code>, the function does nothing.</p> <h2>EXAMPLES</h2>
<p>The following parses <var>b</var> of length <var>bsz</var> and outputs in ANSI terminal format.</p> <pre>struct lowdown_buf *out;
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
<p>lowdown(3), lowdown_term_new(3)</p> <h2>STANDARDS</h2>
<p>ANSI escape codes are described in ISO/IEC 6429, previously ECMA-48.</p>
