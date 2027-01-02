---
title: "lowdown_term_new(3)"
name: "lowdown_term_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_term_new/"
description: "lowdown_term_new – allocate a Markdown terminal renderer"
---

<p><code>lowdown_term_new</code> – allocate a Markdown terminal renderer</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void *
lowdown_term_new(const struct lowdown_opts *opts);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates a terminal renderer using variables in the <var>struct lowdown_opts_term</var> structure. Its fields are documented in lowdown(3). The returned pointer may be used with multiple invocations of lowdown_term_rndr(3) and must be freed with lowdown_term_free(3).</p>
<p>The bits recognised in <var>opts-&gt;oflags</var> are <code>LOWDOWN_NOLINK</code>, <code>LOWDOWN_NORELLINK</code>, <code>LOWDOWN_SHORTLINK</code>, <code>LOWDOWN_TERM_SHORTLINK</code>, <code>LOWDOWN_TERM_NOCOLOUR</code>, and <code>LOWDOWN_TERM_NOLINK</code>.</p> <h2>RETURN VALUES</h2>
<p>Returns a pointer to the renderer or <code>NULL</code> on memory failure. The returned pointer must be freed with lowdown_term_free(3).</p> <h2>EXAMPLES</h2>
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
<p>lowdown(3), lowdown_term_free(3), lowdown_term_rndr(3)</p> <h2>STANDARDS</h2>
<p>ANSI escape codes are described in ISO/IEC 6429, previously ECMA-48.</p>
<p>Hyperlinks are formatted as defined by OSC (Operating System Command) link sequences, which will be ignored for ECMA-48 terminals not configured to display links.</p>
