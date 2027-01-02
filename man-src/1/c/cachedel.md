---
title: "cachedel(1)"
name: "cachedel"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cachedel/"
description: "cachedel – drop pagecache for a file"
---

<p>cachedel – drop pagecache for a file</p> <h2>SYNOPSIS</h2>
<pre><code>cachedel [-n &lt;n&gt;] file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-n &lt;n&gt;</b> &quot;Repeat system call&quot;</dt> 
<dd>Will call posix_fadvise(POSIX_FADV_DONTNEED) <b>&lt;n&gt;</b> in a row.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Call posix_fadvise(POSIX_FADV_DONTNEED) on file.</p>
