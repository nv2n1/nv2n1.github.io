---
title: "cache(8)"
name: "cache"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cache/"
description: "cache – cache parameters"
---

<p>cache – cache parameters</p> <h2>SYNOPSIS</h2>
<pre><code>cache [ -L &lt;line size&gt; ] [ -M &lt;len&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cache</b> tries to determine the characteristics of the memory hierarchy. It attempts to determine the number of caches, the size of each cache, the line size for each cache, and the available memory parallelism at each level in the memory hierarchy. The largest amount of memory it will examine is <i>len</i> bytes.</p>
<p><b>cache</b> first attempts to determine the number and size of caches by measuring the memory latency for various memory sizes. Once it has identified the various caches it then measures the latency, parallelism, and line size for each cache. Unfortunately, determining the cache size merely from latency is exceedingly difficult due to variations in cache replacement and prefetching strategies.</p> <h2>BUGS</h2>
<p><b>cache</b> is an experimental benchmark and is known to fail on many processors. In particular there are a large number of machines with weird caching behavior that confuse <b>cache</b> and prevent it from accurately determining the number and size of the various caches.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), line(8), tlb(8), par_mem(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
