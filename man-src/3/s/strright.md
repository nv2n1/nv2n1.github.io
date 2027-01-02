---
title: "strright(3)"
name: "strright"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strright/"
description: "strright – return a pointer to the beginning of the rightmost n chars in a string"
---

<p>strright – return a pointer to the beginning of the rightmost n chars in a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strright(const char *s, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><i>strright</i> will return a pointer to the first of the <i>n</i> rightmost characters (not counting the '\0') in the string <i>s</i>. It does <i>not</i> make a copy of the string, but will return a pointer into the argument string.</p> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
