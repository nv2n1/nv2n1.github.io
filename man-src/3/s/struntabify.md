---
title: "struntabify(3)"
name: "struntabify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-struntabify/"
description: "struntabify – convert tabs to spaces"
---

<p>struntabify – convert tabs to spaces</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *struntabify(char *str, size_t tabsize);</code></pre><h2>DESCRIPTION</h2>
<p><i>struntabify</i> will convert all tab characters ('\t') in the string <i>str</i> to spaces. Tab positions are at every <i>tabsize</i> columns. The string is supposed to be big enough to hold the conversion, which is done in place.</p> <h2>RETURN VALUE</h2>
<p><i>struntabify</i> will return its first argument.</p> <h2>SEE ALSO</h2>
<p>publib(3), strtabify(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
