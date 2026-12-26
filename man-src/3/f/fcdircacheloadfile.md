---
title: "fcdircacheloadfile(3)"
name: "fcdircacheloadfile"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdircacheloadfile/"
description: "FcDirCacheLoadFile – load a cache file"
---

<p>FcDirCacheLoadFile – load a cache file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcCache * FcDirCacheLoadFile (const FcChar8 *cache_file, struct stat *file_stat);</code></pre><h2>DESCRIPTION</h2>
<p>This function loads a directory cache from <i>cache_file</i>. If <i>file_stat</i> is non-NULL, it will be filled with the results of <a href="/docs/linux/man/2-stat/">stat</a>(2) on the cache file.</p>
