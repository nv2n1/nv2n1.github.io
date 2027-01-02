---
title: "strchange(3)"
name: "strchange"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strchange/"
description: "strchange – replace beginning of string with beginning of another string"
---

<p>strchange – replace beginning of string with beginning of another string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
char *strchange(char *str, size_t changelen,
                  const char *new, size_t newlen);</code></pre><h2>DESCRIPTION</h2>
<p><i>strchange</i> will replace <i>changelen</i> characters from the beginning of <i>str</i> with <i>newlen</i> characters from the beginning of <i>new</i>. The rest of <i>str</i> will moved appropriately.</p> <h2>RETURN VALUE</h2>
<p><i>strchange</i> will return its first argument.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strcpy/">strcpy</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
