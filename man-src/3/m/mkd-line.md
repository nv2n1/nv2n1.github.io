---
title: "mkd-line(3)"
name: "mkd-line"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkd-line/"
description: "mkd_line – do Markdown translation of small items"
---

<p><code>mkd_line</code> – do Markdown translation of small items</p> <h2>LIBRARY</h2>
<p>Markdown (libmarkdown, -lmarkdown)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mkdio.h&gt;
int
mkd_line(char *string, int size, char **doc, int flags);
int
mkd_generateline(char *string, int size, FILE *output, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>Occasionally one might want to do markdown translations on fragments of data, like the title of an weblog article, a date, or a simple signature line. <code>mkd_line</code> and <code>mkd_generateline</code> allow you to do markdown translations on small blocks of text. <code>mkd_line</code> allocates a buffer, then writes the translated text into that buffer, and <code>mkd_generateline</code> writes the output to the specified <var>FILE*</var>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-markdown/">markdown</a>(1), markdown(3), <a href="/docs/linux/man/7-markdown/">markdown</a>(7), <a href="/docs/linux/man/7-mkd-extensions/">mkd-extensions</a>(7), <a href="/docs/linux/man/2-mmap/">mmap</a>(2).</p>
<p>http://daringfireball.net/projects/markdown/syntax</p> <h2>BUGS</h2>
<p>Error handling is minimal at best.</p>
