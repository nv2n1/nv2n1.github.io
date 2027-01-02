---
title: "strmove(3)"
name: "strmove"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strmove/"
description: "strmove – make a copy of a string, handling overlapping strings"
---

<p>strmove – make a copy of a string, handling overlapping strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strmove(char *tgt, const char *src);</code></pre><h2>DESCRIPTION</h2>
<p><i>strmove</i> copies the string <i>src</i> to <i>tgt</i>, just like <i><a href="/docs/linux/man/3-strcpy/">strcpy</a></i>(3), but handles overlapping moves correctly (cf. <i><a href="/docs/linux/man/3-memcpy/">memcpy</a></i>(3) vs. <i><a href="/docs/linux/man/3-memmove/">memmove</a></i>(3)).</p> <h2>RETURN VALUE</h2>
<p><i>strmove</i> returns <i>tgt</i>.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strcpy/">strcpy</a>(3), <a href="/docs/linux/man/3-memcpy/">memcpy</a>(3), <a href="/docs/linux/man/3-memmove/">memmove</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
