---
title: "fccachesubdir(3)"
name: "fccachesubdir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccachesubdir/"
description: "FcCacheSubdir – Return the i'th subdirectory."
---

<p>FcCacheSubdir – Return the i'th subdirectory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
const FcChar8 * FcCacheSubdir (const FcCache *cache, int i);</code></pre><h2>DESCRIPTION</h2>
<p>The set of subdirectories stored in a cache file are indexed by this function, <i>i</i> should range from 0 to <i>n</i>-1, where <i>n</i> is the return value from FcCacheNumSubdir.</p>
