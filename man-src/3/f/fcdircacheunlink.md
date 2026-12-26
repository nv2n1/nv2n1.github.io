---
title: "fcdircacheunlink(3)"
name: "fcdircacheunlink"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdircacheunlink/"
description: "FcDirCacheUnlink – Remove all caches related to dir"
---

<p>FcDirCacheUnlink – Remove all caches related to dir</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcDirCacheUnlink (const FcChar8 *dir, FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Scans the cache directories in <i>config</i>, removing any instances of the cache file for <i>dir</i>. Returns FcFalse when some internal error occurs (out of memory, etc). Errors actually unlinking any files are ignored.</p>
