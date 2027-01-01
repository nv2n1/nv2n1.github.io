---
title: "markdown(3)"
name: "markdown"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdown/"
description: "markdown – process Markdown documents"
---

<p><code>markdown</code> – process Markdown documents</p> <h2>LIBRARY</h2>
<p>Markdown (libmarkdown, -lmarkdown)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mkdio.h&gt;
MMIOT
*mkd_in(FILE *input, int flags);
MMIOT
*mkd_string(char *string, int size, int flags);
int
markdown(MMIOT *doc, FILE *output, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>These functions convert <i>Markdown</i> documents and strings into HTML. <code>markdown</code>() processes an entire document, while <code>mkd_text</code>() processes a single string.</p>
<p>To process a file, you pass a FILE* to <code>mkd_in</code>(), and if it returns a nonzero value you pass that in to <code>markdown</code>(), which then writes the converted document to the specified <i>FILE*</i>. If your input has already been written into a string (generated input or a file opened with <a href="/docs/linux/man/2-mmap/">mmap</a>(2)) you can feed that string to <code>mkd_string</code>() and pass its return value to <code>markdown.</code>()</p>
<p><code>Markdown</code>() accepts the following flag values (or-ed together if needed) to restrict how it processes input:</p>
<dl> 
<dt><var>MKD_NOLINKS</var></dt> 
<dd>Don't do link processing, block <i>&lt;a&gt;</i> tags.</dd> 
<dt><var>MKD_NOIMAGE</var></dt> 
<dd>Don't do image processing, block <i>&lt;img&gt;</i>.</dd> 
<dt><var>MKD_NOPANTS</var></dt> 
<dd>Don't run <i>smartypants()</i>.</dd> 
<dt><var>MKD_NOHTML</var></dt> 
<dd>Don't allow raw html through AT ALL</dd> 
<dt><var>MKD_STRICT</var></dt> 
<dd>Disable superscript and relaxed emphasis.</dd> 
<dt><var>MKD_TAGTEXT</var></dt> 
<dd>Process text to put inside an html tag (ID=, NAME=, &lt;title&gt;, &amp;tc); no <i>&lt;em&gt;</i>, no <i>&lt;bold&gt;</i>, no html or <i>[]</i> expansion.</dd> 
<dt><var>MKD_NO_EXT</var></dt> 
<dd>Don't allow pseudo-protocols.</dd> 
<dt><var>MKD_CDATA</var></dt> 
<dd>Generate code for xml <i>![CDATA[...]]</i>.</dd> 
<dt><var>MKD_NOSUPERSCRIPT</var></dt> 
<dd>Don't generate superscripts. Emphasis happens _everywhere_</dd> 
<dt><var>MKD_NOTABLES</var></dt> 
<dd>Disallow tables.</dd> 
<dt><var>MKD_NOSTRIKETHROUGH</var></dt> 
<dd>Forbid <i>~~strikethrough~~</i>.</dd> 
<dt><var>MKD_TOC</var></dt> 
<dd>Do table-of-contents processing.</dd> 
<dt><var>MKD_1_COMPAT</var></dt> 
<dd>Compatibility with MarkdownTest_1.0</dd> 
<dt><var>MKD_AUTOLINK</var></dt> 
<dd>Make <i>http://foo.com</i> into a link even without <i>&lt;&gt; s.</i></dd> 
<dt><var>MKD_SAFELINK</var></dt> 
<dd>Paranoid check for link protocol.</dd> 
<dt><var>MKD_NOHEADER</var></dt> 
<dd>Don't process header blocks.</dd> 
<dt><var>MKD_TABSTOP</var></dt> 
<dd>Expand tabs to 4 spaces.</dd> 
<dt><var>MKD_NODIVQUOTE</var></dt> 
<dd>Forbid <i>&gt;%class%</i> blocks.</dd> 
<dt><var>MKD_NOALPHALIST</var></dt> 
<dd>Forbid alphabetic lists.</dd> 
<dt><var>MKD_NODLIST</var></dt> 
<dd>Forbid definition lists.</dd> 
<dt><var>MKD_NODLDISCOUNT</var></dt> 
<dd>Disable the discount definition list syntax style.</dd> 
<dt><var>MKD_DLEXTRA</var></dt> 
<dd>Enable the extra definition list syntax style.</dd> 
<dt><var>MKD_EXTRA_FOOTNOTE</var></dt> 
<dd>Enable markdown extra-style footnotes.</dd> 
<dt><var>MKD_NOSTYLE</var></dt> 
<dd>Do not extract (omit) &lt;style/&gt; blocks from the output.</dd> 
<dt><var>MKD_FENCEDCODE</var></dt> 
<dd>Allow fenced code blocks.</dd> 
<dt><var>MKD_IDANCHOR</var></dt> 
<dd>Use id= anchors instead of &lt;a name=/&gt; for table-of-contents links.</dd> 
<dt><var>MKD_GITHUBTAGS</var></dt> 
<dd>Allow underscore and dash in passed through element names.</dd> 
<dt><var>MKD_URLENCODEDANCHOR</var></dt> 
<dd>Use html5 encoding for multibyte and nonalphanumeric characters rather than hex expansion in toc links.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><code>markdown</code>() returns 0 on success, 1 on failure. The <code>mkd_in</code>() and <code>mkd_string</code>() functions return a MMIOT* on success, null on failure.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-markdown/">markdown</a>(1), mkd-callbacks(3), mkd-functions(3), mkd-line(3), <a href="/docs/linux/man/7-markdown/">markdown</a>(7), <a href="/docs/linux/man/7-mkd-extensions/">mkd-extensions</a>(7), <a href="/docs/linux/man/2-mmap/">mmap</a>(2).</p>
<p>http://daringfireball.net/projects/markdown/syntax</p> <h2>BUGS</h2>
<p>Error handling is minimal at best.</p>
<p>The <var>MMIOT</var> created by <code>mkd_string</code>() is deleted by the <code>markdown</code> function.</p>
