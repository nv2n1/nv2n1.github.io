---
title: "lowdown_html_new(3)"
name: "lowdown_html_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_html_new/"
description: "lowdown_html_new – allocate a Markdown HTML renderer"
---

<p><code>lowdown_html_new</code> – allocate a Markdown HTML renderer</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void *
lowdown_html_new(const struct lowdown_opts *opts);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates an HTML5 renderer using <var>opts-&gt;flags</var>, or zero if <var>opts</var> is <code>NULL</code>. This field is documented in lowdown(3). The returned pointer may be used with multiple invocations of lowdown_html_rndr(3) and must be freed with lowdown_html_free(3).</p>
<p>The bits recognised in <var>opts-&gt;oflags</var> are <code>LOWDOWN_HTML_OWASP</code>, <code>LOWDOWN_HTML_NUM_ENT</code>, <code>LOWDOWN_HTML_HEAD_IDS</code>, <code>LOWDOWN_HTML_HARD_WRAP</code>, <code>LOWDOWN_SKIP_HTML</code>, <code>LOWDOWN_HTML_ESCAPE</code>, <code>LOWDOWN_HTML_CALLOUT_MDN</code>, <code>LOWDOWN_HTML_CALLOUT_GFM</code>, and <code>LOWDOWN_STANDALONE</code>.</p> <h2>RETURN VALUES</h2>
<p>Returns a pointer to the renderer or <code>NULL</code> on memory failure. The returned pointer must be freed with lowdown_html_free(3).</p> <h2>EXAMPLES</h2>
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
<p>lowdown(3), lowdown_html_free(3), lowdown_html_rndr(3)</p> <h2>STANDARDS</h2>
<p>The referenced HTML5 standard is <a href="https://www.w3.org/TR/html52">HTML5.2</a>. Output is compatible with prior HTML5 standards.</p>
