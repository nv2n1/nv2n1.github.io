---
title: "lowdown_gemini_free(3)"
name: "lowdown_gemini_free"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_gemini_free/"
description: "lowdown_gemini_free – free a Markdown gemini renderer"
---

<p><code>lowdown_gemini_free</code> – free a Markdown gemini renderer</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void
lowdown_gemini_free(void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Frees the gemini renderer created with lowdown_gemini_new(3). If <var>arg</var> is <code>NULL</code>, the function does nothing.</p> <h2>EXAMPLES</h2>
<p>The following parses <var>b</var> of length <var>bsz</var> and outputs in Gemini format.</p> <pre>struct lowdown_buf *out;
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
if ((rndr = lowdown_gemini_new(NULL)) == NULL)
	err(1, NULL);
if (!lowdown_gemini_rndr(out, rndr, n))
	err(1, NULL);

fwrite(out-&gt;data, 1, out-&gt;size, stdout);

lowdown_gemini_free(rndr);
lowdown_buf_free(out);
lowdown_node_free(n);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_gemini_new(3)</p> <h2>STANDARDS</h2>
<p>The gemini “gemtext” format is documented in <a href="https://geminiprotocol.net">Project Gemini</a>. The version at the time of writing is 0.24.1.</p>
