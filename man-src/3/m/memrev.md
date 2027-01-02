---
title: "memrev(3)"
name: "memrev"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memrev/"
description: "memrev – reverse an array in place"
---

<p>memrev – reverse an array in place</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void *memrev(void *block, size_t elsize, size_t elnum);</code></pre><h2>DESCRIPTION</h2>
<p><i>memrev</i> will reverse an array, by swapping the contents of its elements.</p> <h2>RETURN VALUE</h2>
<p><i>memrev</i> returns its first argument.</p> <h2>EXAMPLE</h2>
<p>To reverse an integer array one might do the following.</p>

<pre>int array[4] = { 1, 2, 3, 4 };
memrev(array, sizeof(array[0]), 4);

This will result in the array being { 4, 3, 2, 1 }.</pre> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strrev/">strrev</a>(3), memshuffle(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
