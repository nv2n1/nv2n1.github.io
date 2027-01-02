---
title: "struncstr(3)"
name: "struncstr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-struncstr/"
description: "struncstr – convert printable C string notation to a memory block"
---

<p>struncstr – convert printable C string notation to a memory block</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void struncstr(void *block, const char *str, size_t max);</code></pre><h2>DESCRIPTION</h2>
<p><i>struncstr</i> converts a C string literal to the memory block it describes by converting all escape sequences to single characters. See a C reference manual or <i>strcstr</i>(3) for a description of the C string literal notation.</p>
<p><i>max</i> is the maximum number of characters to store into the memory block.</p> <h2>SEE ALSO</h2>
<p>publib(3), strcstr(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
