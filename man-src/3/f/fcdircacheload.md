---
title: "fcdircacheload(3)"
name: "fcdircacheload"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdircacheload/"
description: "FcDirCacheLoad – load a directory cache"
---

<p>FcDirCacheLoad – load a directory cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcCache * FcDirCacheLoad (const FcChar8 *dir, FcConfig *config, FcChar8 **cache_file);</code></pre><h2>DESCRIPTION</h2>
<p>Loads the cache related to <i>dir</i>. If no cache file exists, returns NULL. The name of the cache file is returned in <i>cache_file</i>, unless that is NULL. See also FcDirCacheRead.</p>
