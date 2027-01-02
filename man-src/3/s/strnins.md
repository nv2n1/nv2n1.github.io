---
title: "strnins(3)"
name: "strnins"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strnins/"
description: "strnins – insert prefix of a string at the beginning of another string"
---

<p>strnins – insert prefix of a string at the beginning of another string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strnins(char *tgt, const char *src, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><i>strins</i> inserts upto <i>n</i> characters from the beginning of the <i>src</i> string at the beginning of the <i>tgt</i> string. The strings must not overlap. The target string must contain enough memory to hold both strings.</p> <h2>RETURN VALUE</h2>
<p><i>strnins</i> returns its first argument.</p> <h2>EXAMPLE</h2>
<p>See the manual page for <i>strdel</i>(3) for an example.</p> <h2>SEE ALSO</h2>
<p>publib(3), strdel(3), strins(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
