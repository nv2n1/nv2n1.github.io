---
title: "lowdown_doc_new(3)"
name: "lowdown_doc_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_doc_new/"
description: "lowdown_doc_new – allocate a Markdown parser"
---

<p><code>lowdown_doc_new</code> – allocate a Markdown parser</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
struct lowdown_doc *
lowdown_doc_new(const struct lowdown_opts *opts);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates a Markdown parser instance with configuration <var>opts</var>. If <var>opts</var> is <code>NULL</code>, all values are assumed to be zero except for the maximum parse depth, which is fixed at 128.</p>
<p>The returned instance may be used with multiple invocations of lowdown_doc_parse(3).</p> <h2>RETURN VALUES</h2>
<p>Returns a pointer to the parser or <code>NULL</code> on memory allocation failure. The returned pointer must be freed with a call to lowdown_doc_free(3).</p>
<p>Any pointer values in <var>opts</var>, such as those in <var>meta</var> and <var>metaovr</var>, are copied over, so they need not persist after being passed to <code>lowdown_doc_new</code>().</p> <h2>EXAMPLES</h2>
<p>The following parses <var>b</var> if length <var>bsz</var> and throws away the result.</p> <pre>struct lowdown_doc *doc;
struct lowdown_node *n;

if ((doc = lowdown_doc_new(NULL)) == NULL)
	err(1, NULL);
if ((n = lowdown_doc_parse(doc, NULL, b, bsz, NULL)) == NULL)
	err(1, NULL);

lowdown_node_free(n);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_doc_free(3), lowdown_doc_parse(3)</p>
