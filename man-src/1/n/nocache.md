---
title: "nocache(1)"
name: "nocache"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nocache/"
description: "nocache – don't use Linux page cache on given command"
---

<p>nocache – don't use Linux page cache on given command</p> <h2>SYNOPSIS</h2>
<pre><code>nocache [-n &lt;n&gt;] command [argument...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-n &lt;n&gt;</b> &quot;Set number of fadvise calls&quot;</dt> 
<dd>Execute the `posix_fadvise` system call <b>&lt;n&gt;</b> times in a row. Depending on your machine, this might give better results (use it if in your tests `nocache` fails to eradicate pages from cache properly).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The `nocache` tool tries to minimize the effect an application has on the Linux file system cache. This is done by intercepting the `open` and `close` system calls and calling `posix_fadvise` with the `POSIX_FADV_DONTNEED` parameter. Because the library remembers which pages (ie., 4K-blocks of the file) were already in file system cache when the file was opened, these will not be marked as &quot;don't need&quot;, because other applications might need that, although they are not actively used (think: hot standby).</p>
 <h2>ALTERNATIVE: HOW TO USE CGROUPS TO RESTRICT CACHE USE</h2>
<p>If your use case is a backup processes that should not interfere with the present state of the cache too much, consider using cgroups instead. They're much cleaner and carry less overhead than this tool.</p>
<p>For example, if your system uses systemd, you can do:</p>
<p><b>systemd-run --scope --property=MemoryLimit=500M</b> -- <i>backup command</i></p>
<p>For more info, see the README on https://github.com/Feh/nocache</p>
