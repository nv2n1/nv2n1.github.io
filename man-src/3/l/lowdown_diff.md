---
title: "lowdown_diff(3)"
name: "lowdown_diff"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_diff/"
description: "lowdown_diff – compute difference between parsed Markdown trees"
---

<p><code>lowdown_diff</code> – compute difference between parsed Markdown trees</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
struct lowdown_node *
lowdown_diff(const struct lowdown_node *nold, const struct lowdown_node *nnew, size_t *maxn);</code></pre><h2>DESCRIPTION</h2>
<p>Computes the difference between two Markdown trees, the source <var>nold</var> and destination <var>nnew</var>, parsed by lowdown_doc_parse(3). It uses the <var>enum lowdown_chng</var> type in the return tree's nodes to dictate insertions into and deletions from <var>nold</var>. The <var>maxn</var> argument, if not <code>NULL</code>, is set to one greater than the highest node identifier of the returned tree.</p> <h2>RETURN VALUES</h2>
<p>Returns a pointer to the difference tree or <code>NULL</code> on memory exhaustion. The pointer must be freed with lowdown_node_free(3).</p> <h2>EXAMPLES</h2>
<p>The following parses and compares <var>old</var> of length <var>osz</var> and <var>new</var> of length <var>nsz</var>. It first allocates the parser, then the document, then the renderer (HTML is used in this case). Then it passes output to the renderer, prints it, and cleans up resources. On any memory errors, it exits with <a href="/docs/linux/man/3-err/">err</a>(3).</p> <pre>struct lowdown_doc *doc;
struct lowdown_node *no, *nn, *diff;
struct lowdown_buf *ob;
void *rndr;

if ((doc = lowdown_doc_new(NULL)) == NULL)
	err(1, NULL);
if ((no = lowdown_doc_parse(doc, NULL, old, osz, NULL)) == NULL)
	err(1, NULL);
if ((nn = lowdown_doc_parse(doc, NULL, new, nsz, NULL)) == NULL)
	err(1, NULL);
if ((diff = lowdown_diff(no, nn, NULL)) == NULL)
	err(1, NULL);
if ((rndr = lowdown_html_new(NULL)) == NULL)
	err(1, NULL);
if ((ob = lowdown_buf_new(1024)) == NULL)
	err(1, NULL);
if (!lowdown_html_rndr(ob, rndr, diff))
	err(1, NULL);

fwrite(stdout, 1, ob-&gt;size, ob-&gt;data);

lowdown_buf_free(ob);
lowdown_html_rndr_free(rndr);
lowdown_node_free(no);
lowdown_node_free(nn);
lowdown_node_free(diff);
lowdown_doc_free(doc);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3)</p>
<p><cite>Gregory Cobena, Serge Abiteboul, and Amelie Marian, Detecting Changes in XML Documents, <a href="https://www.cs.rutgers.edu/~amelie/papers/2002/diff.pdf">https://www.cs.rutgers.edu/~amelie/papers/2002/diff.pdf</a>, 2002.</cite></p>
<p><cite>Wu Sun, Manber Udi, and Myers Gene, An O(NP) sequence comparison algorithm, <i>Issue 6</i>, <i>Information Processing Letters</i>, Volume 35, 1990.</cite></p>
