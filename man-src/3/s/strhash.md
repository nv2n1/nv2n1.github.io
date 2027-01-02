---
title: "strhash(3)"
name: "strhash"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strhash/"
description: "strhash – hash function for strings"
---

<p>strhash – hash function for strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
unsigned long strhash(const char *s);</code></pre><h2>DESCRIPTION</h2>
<p><i>strhash</i> is a hash function for strings. It uses an algorithm that tries to be good in most cases, but it is often possible to use a better algorithm that takes better into account the characteristics of the data for a given application. However, <i>strhash</i> often good enough; test it before spending time to develop a better one.</p> <h2>RETURN VALUE</h2>
<p><i>strhash</i> returns the computed hash value. Note that the value is not scaled into any particular range (all values that an unsigned long can take are possible). The caller will have to do the scaling himself.</p> <h2>SEE ALSO</h2>
<p>publib(3), hashtab(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
