---
title: "cachestats(1)"
name: "cachestats"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cachestats/"
description: "cachestats – print cache statistics for a file"
---

<p>cachestats – print cache statistics for a file</p> <h2>SYNOPSIS</h2>
<pre><code>cachestats [-qv] file</code></pre><h2>DESCRIPTION</h2>
<p>Print number of cached vs. not-cached pages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> &quot;Verbose mode&quot;</dt> 
<dd>Print verbose cache map, where each page that is present in the cache is marked with `x`.</dd> 
<dt><b>-q</b> &quot;Quiet mode&quot;</dt> 
<dd>The exit status is 0 (success) if the file is fully cached.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ cachestats -v ~/somefile.mp3
pages in cache: 85/114 (74.6%)  [filesize=453.5K, pagesize=4K]
cache map:
     0: |x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|
    32: |x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|
    64: |x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x|x| | | | | | | | | | | | |
    96: | | | | | | | | | | | | | | | | | |x|
</pre> <h2>SEE ALSO</h2>
<p>Also, you can use `vmstat 1` to view cache statistics.</p>
