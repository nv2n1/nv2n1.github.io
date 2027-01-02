---
title: "strdiff(3)"
name: "strdiff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strdiff/"
description: "strdiff – locate first difference between two strings"
---

<p>strdiff – locate first difference between two strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
size_t strdiff(const char *str1, const char *str2);</code></pre><h2>DESCRIPTION</h2>
<p><i>strdiff</i> finds the first character from the beginning that is different in the two strings <i>str1</i> and <i>str2</i>. The terminating zero characters are considered different.</p> <h2>RETURN VALUE</h2>
<p><i>strdiff</i> returns a the offset of the first pair of differring characters (or the offset of the first zero character it finds).</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-string/">string</a>(3), <a href="/docs/linux/man/3-strcmp/">strcmp</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
