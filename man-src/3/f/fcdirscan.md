---
title: "fcdirscan(3)"
name: "fcdirscan"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdirscan/"
description: "FcDirScan – scan a font directory without caching it"
---

<p>FcDirScan – scan a font directory without caching it</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcDirScan (FcFontSet *set, FcStrSet *dirs, FcFileCache *cache, FcBlanks *blanks, const FcChar8 *dir, FcBool force);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>cache</i> is not zero or if <i>force</i> is FcFalse, this function currently returns FcFalse. Otherwise, it scans an entire directory and adds all fonts found to <i>set</i>. Any subdirectories found are added to <i>dirs</i>. Calling this function does not create any cache files. Use FcDirCacheRead() if caching is desired.</p>
