---
title: "memins(3)"
name: "memins"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memins/"
description: "memins – insert bytes at beginning of memory block"
---

<p>memins – insert bytes at beginning of memory block</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void *memins(void *tgt, size_t tgtsize, const void *src, size_t srcsize);</code></pre><h2>DESCRIPTION</h2>
<p><i>memins</i> inserts <i>srcsize</i> bytes from <i>src</i> at the beginning of <i>tgt</i>, but moves the first <i>tgtsize</i> out of the way. The source and target memory blocks must not overlap.</p> <h2>RETURN VALUE</h2>
<p><i>memins</i> returns its first argument.</p> <h2>EXAMPLE</h2>
<p>To insert a new element at the <i>i</i>th position of an array, one might do the following.</p>

<pre>int new, array[10];
memins(array+i, (10-i-1)*sizeof(array[0]), &amp;new, sizeof(new));

</pre><p>Please note that the above code carefully avoids the trap of moving the last element of the array past the end of the array.</p><h2>SEE ALSO</h2>
<p>publib(3), strins(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
