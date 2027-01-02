---
title: "memshuffle(3)"
name: "memshuffle"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memshuffle/"
description: "memshuffle – make an array be in random order"
---

<p>memshuffle – make an array be in random order</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void *memshuffle(void *block, size_t elsize, size_t elnum);</code></pre><h2>DESCRIPTION</h2>
<p><i>memshuffle</i> will move around the elements of an array in a random fashion. It uses the standard library function <i><a href="/docs/linux/man/3-rand/">rand</a></i>(3) to get the pseudo-random numbers it needs. The caller must set a suitable seed with <i><a href="/docs/linux/man/3-srand/">srand</a></i>(3).</p> <h2>RETURN VALUE</h2>
<p><i>memshuffle</i> returns its first argument.</p> <h2>EXAMPLE</h2>
<p>To shuffle an integer array one might do the following.</p>

<pre>int array[4] = { 1, 2, 3, 4 };
memshuffle(array, sizeof(array[0]), 4);
</pre> <h2>BUGS</h2>
<p>On many systems <i><a href="/docs/linux/man/3-rand/">rand</a></i>(3) is not of very good quality. However, it is the only random number generator that can be assumed to exist. Making it possible for the caller to provide an alternate source of random numbers (e.g., via a function pointer) is perhaps too more trouble than its worth. A better way would be for everyone to fix their <i>rand</i>'s.</p> <h2>SEE ALSO</h2>
<p>publib(3), memrev(3), <a href="/docs/linux/man/3-rand/">rand</a>(3), <a href="/docs/linux/man/3-srand/">srand</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
