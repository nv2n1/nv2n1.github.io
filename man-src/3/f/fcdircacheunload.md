---
title: "fcdircacheunload(3)"
name: "fcdircacheunload"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdircacheunload/"
description: "FcDirCacheUnload – unload a cache file"
---

<p>FcDirCacheUnload – unload a cache file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcDirCacheUnload (FcCache *cache);</code></pre><h2>DESCRIPTION</h2>
<p>This function dereferences <i>cache</i>. When no other references to it remain, all memory associated with the cache will be freed.</p>
