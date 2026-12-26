---
title: "fcdircacheclean(3)"
name: "fcdircacheclean"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdircacheclean/"
description: "FcDirCacheClean – Clean up a cache directory"
---

<p>FcDirCacheClean – Clean up a cache directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcDirCacheClean (const FcChar8 *cache_dir, FcBool verbose);</code></pre><h2>DESCRIPTION</h2>
<p>This tries to clean up the cache directory of <i>cache_dir</i>. This returns FcTrue if the operation is successfully complete. otherwise FcFalse.</p> <h2>SINCE</h2>
<p>version 2.9.91</p>
