---
title: "lowdown_file(3)"
name: "lowdown_file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_file/"
description: "lowdown_file – parse a Markdown file into formatted output"
---

<p><code>lowdown_file</code> – parse a Markdown file into formatted output</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
int
lowdown_file(const struct lowdown_opts *opts, FILE *in, char **ret, size_t *retsz, struct lowdown_metaq *metaq);</code></pre><h2>DESCRIPTION</h2>
<p>Parses a lowdown(5) file stream <var>in</var> into an output buffer <var>ret</var> of size <var>retsz</var> according to configuration <var>opts</var>. The output format is specified by <var>opts-&gt;type</var>. If <code>LOWDOWN_METADATA</code> is set in <var>opts-&gt;feat</var> and <var>metaq</var> is not <code>NULL</code>, <var>metaq</var> is filled with metadata rendered in the given output format.</p>
<p>On success, the caller is responsible for freeing <var>ret</var> and <var>metaq</var>.</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure, non-zero on success. On failure, the values pointed to by <var>res</var> and <var>rsz</var> are undefined.</p> <h2>EXAMPLES</h2>
<p>The following parses standard input into a standalone HTML5 document. It enables footnotes, autolinks, tables, superscript, strikethrough, fenced codeblocks, commonmark, definition lists, extended image attributes, and metadata processing. The output passes through raw HTML and has smart typography.</p> <pre>struct lowdown_opts opts;
char *buf;
size_t bufsz;

memset(&amp;opts, 0, sizeof(struct lowdown_opts));
opts.type = LOWDOWN_HTML;
opts.feat = LOWDOWN_FOOTNOTES |
	LOWDOWN_AUTOLINK |
	LOWDOWN_TABLES |
	LOWDOWN_SUPER |
	LOWDOWN_STRIKE |
	LOWDOWN_FENCED |
	LOWDOWN_COMMONMARK |
	LOWDOWN_DEFLIST |
	LOWDOWN_IMG_EXT |
	LOWDOWN_METADATA;
opts.oflags = LOWDOWN_HTML_HEAD_IDS |
	LOWDOWN_HTML_NUM_ENT |
	LOWDOWN_HTML_OWASP |
	LOWDOWN_SMARTY |
	LOWDOWN_STANDALONE;
if (!lowdown_file(&amp;opts, stdin, &amp;buf, &amp;bufsz, NULL))
	errx(1, &quot;lowdown_file&quot;);
fwrite(buf, 1, bufsz, stdout);
free(buf);</pre> <h2>SEE ALSO</h2>
<p>lowdown(3), lowdown_metaq_free(3)</p>
