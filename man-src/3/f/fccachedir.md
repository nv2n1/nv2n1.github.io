---
title: "fccachedir(3)"
name: "fccachedir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccachedir/"
description: "FcCacheDir – Return directory of cache"
---

<p>FcCacheDir – Return directory of cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
const FcChar8 * FcCacheDir (const FcCache *cache);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the directory from which the cache was constructed.</p>
