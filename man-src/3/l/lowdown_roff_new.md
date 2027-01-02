---
title: "lowdown_roff_new(3)"
name: "lowdown_roff_new"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_roff_new/"
description: "lowdown_roff_new – allocate a roff renderer for lowdown documents"
---

<p><code>lowdown_roff_new</code> – allocate a roff renderer for lowdown documents</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
void *
lowdown_roff_new(const struct lowdown_opts *opts);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates a roff renderer using <var>opts-&gt;oflags</var> and <var>opts-&gt;type</var>, or zero and <code>LOWDODN_MS</code>, respectively, if <var>opts</var> is <code>NULL</code>. These are documented in lowdown(3). The returned pointer may be used with multiple invocations of lowdown_roff_rndr(3) and must be freed with lowdown_roff_free(3).</p>
<p>The bits recognised in <var>opts-&gt;oflags</var> are <code>LOWDOWN_ROFF_ENDNOTES</code>, <code>LOWDOWN_ROFF_GROFF</code>, <code>LOWDOWN_NOLINK</code>, <code>LOWDOWN_NORELLINK</code>, <code>LOWDOWN_ROFF_NUMBERED</code>, <code>LOWDOWN_SHORTLINK</code>, <code>LOWDOWN_SKIP_HTML</code>, <code>LOWDOWN_ROFF_MANPAGE</code>, and <code>LOWDOWN_STANDALONE</code>.</p>
<p>The values recognised in <var>opts-&gt;type</var> are <code>LOWDOWN_MAN</code>, <code>LOWDOWN_MDOC</code>, and <code>LOWDODN_MS</code>: anything else triggers <code>LOWDODN_MS</code>.</p>
<p>If <code>LOWDOWN_ROFF_GROFF</code> is set in <code>LOWDOWN_MAN</code> mode, macros from the <var>man-ext</var> package as well as the original <var>man</var> are used in output. These are supported by both groff and mandoc. If in <code>LOWDODN_MS</code> mode, GNU extensions to <var>ms</var> are used along with <var>mspdf</var>. These are only supported by groff.</p>
<p><code>LOWDOWN_ROFF_ENDNOTES</code> delays printing of footnotes until the end of a document. Does not affect <code>LOWDOWN_MAN</code> and <code>LOWDOWN_MDOC</code> documents, which structurally only support endnotes.</p>
<p>The allocated rendered will use constant-width fonts &quot;CR&quot; (regular), &quot;CB&quot; (bold), &quot;CI&quot; (italic), and &quot;CBI&quot; (bold-italic). Override the defaults with variables in the <var>struct lowdown_opts_nroff</var> structure.</p>
<p>This function used to be called <code>lowdown_nroff_new</code>().</p> <h2>RETURN VALUES</h2>
<p>Returns a pointer to the renderer or <code>NULL</code> on memory failure. The returned pointer must be freed with lowdown_roff_free(3).</p> <h2>EXAMPLES</h2>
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
<p>lowdown(3), lowdown_roff_free(3), lowdown_roff_rndr(3),</p>
<p>This uses both the original troff <var>man</var> macros for Version 7 AT&amp;T UNIX, defined in <a href="/docs/linux/man/7-man/">man</a>(7), and the <var>man-ext</var> groff extensions. Both are implemented in mandoc.</p>
<p>The <var>mdoc</var> macros are defined in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7).</p>
<p>The troff <var>ms</var> macros are defined in <a href="/docs/linux/man/7-groff_ms/">groff_ms</a>(7), with the <var>mspdf</var> groff extensions described in &quot;Portable Document Format Publishing with GNU Troff&quot; by Keith Marshall. Neither are implemented in mandoc.</p> <h2>CAVEATS</h2>
<p>The default constant-width fonts may not available for the formatter's output device (for example, the terminal). In this case, the formatter may raise a warning and ignore the font.</p>
