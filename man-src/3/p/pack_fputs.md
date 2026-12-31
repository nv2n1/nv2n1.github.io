---
title: "pack_fputs(3)"
name: "pack_fputs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fputs/"
description: "pack_fputs – Writes a string to the stream. Allegro game programming library."
---

<p>pack_fputs – Writes a string to the stream. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int pack_fputs(const char *p, PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Writes a string to the stream `f'. The input string is converted from the current text encoding format to UTF-8 before writing. Newline characters are written as `\r\n' on DOS and Windows platforms. If you don't want this behaviour, use pack_fwrite() and/or pack_putc() instead.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success or a negative number on error.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen</b>(3alleg4), <b>pack_fopen_chunk</b>(3alleg4), <b>pack_fwrite</b>(3alleg4), <b>pack_putc</b>(3alleg4)</p>
