---
title: "lowdown_doc_parse(3)"
name: "lowdown_doc_parse"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_doc_parse/"
description: "lowdown_doc_parse – parse a Markdown document into an AST"
---

<p><code>lowdown_doc_parse</code> – parse a Markdown document into an AST</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
struct lowdown_node *
lowdown_doc_parse(struct lowdown_doc *doc, size_t *maxn, const char *input, size_t inputsz, struct lowdown_metaq *metaq);</code></pre><h2>DESCRIPTION</h2>
<p>Parse a lowdown(5) document <var>input</var> of length <var>inputsz</var> into an AST with the parser <var>doc</var>. The <var>maxn</var> argument, if not <code>NULL</code>, is set to one greater than the highest node identifier. Its value is undefined if the function returns <code>NULL</code>.</p>
<p>If <var>metaq</var> is not <code>NULL</code>, it is filled in with document metadata (if any). Metadata key names are canonicalised and duplicate names are ignored. The results should be freed with lowdown_metaq_free(3).</p>
<p>This function may be invoked multiple times with a single <var>doc</var> and different input.</p> <h2>RETURN VALUES</h2>
<p>Returns the root of the parse tree or <code>NULL</code> on memory allocation failure. If not <code>NULL</code>, the returned node is always of type <code>LOWDOWN_ROOT</code>.</p> <h2>EXAMPLES</h2>
<p>The following parses <var>b</var> of length <var>bsz</var>. It first allocates the parser, then the document, then the renderer (HTML is used in this case). Then it passes output to the renderer, prints it, and cleans up resources. On any memory errors, it exits with <a href="/docs/linux/man/3-err/">err</a>(3).</p> <pre>struct lowdown_doc *doc;
struct lowdown_node *n;
struct lowdown_buf *ob;
void *rndr;

if ((doc = lowdown_doc_new(NULL)) == NULL)
	err(1, NULL);
if ((n = lowdown_doc_parse(doc, NULL, b, bsz, NULL)) == NULL)
	err(1, NULL);
if ((rndr = lowdown_html_new(NULL)) == NULL)
	err(1, NULL);
if ((ob = lowdown_buf_new(1024)) == NULL)
	err(1, NULL);
if (!lowdown_html_rndr(ob, rndr, n))
	err(1, NULL);

fwrite(stdout, 1, ob-&gt;size, ob-&gt;data);

lowdown_buf_free(ob);
lowdown_html_rndr_free(rndr);
lowdown_node_free(n);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3)</p>
