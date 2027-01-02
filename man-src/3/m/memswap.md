---
title: "memswap(3)"
name: "memswap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memswap/"
description: "memswap – swap the contents of two memory blocks"
---

<p>memswap – swap the contents of two memory blocks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void memswap(void *block1, void *block2, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p><i>memswap</i> will swap the contents of the two blocks pointed by its first two arguments. The last argument gives the size of the memory blocks.</p> <h2>EXAMPLE</h2>
<p>To swap two structs, one might do the following.</p>

<pre>struct tm tm1, tm2;
memswap(&amp;tm1, &amp;tm2, sizeof(struct tm));
</pre> <h2>BUGS</h2>
<p>Using <i>memswap</i> to swap small portions of memory is inefficient. It is not worth it to use it to swap variables of any of the basic types, for instance. Use inline code for such cases. However, for large portions of memory, e.g., arrays, it is convenient.</p>
<p><i>memswap</i> can't swap variables whose address can't be taken. This excludes variables with the <b>register</b> specifier and bitfields in structs. But then, there is no way to write a function (or macro) that can handle any kind of arguments. Life is hard.</p> <h2>SEE ALSO</h2>
<p>publib(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
