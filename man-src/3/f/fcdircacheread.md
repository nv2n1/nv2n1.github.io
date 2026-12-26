---
title: "fcdircacheread(3)"
name: "fcdircacheread"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdircacheread/"
description: "FcDirCacheRead – read or construct a directory cache"
---

<p>FcDirCacheRead – read or construct a directory cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcCache * FcDirCacheRead (const FcChar8 *dir, FcBool force, FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>This returns a cache for <i>dir</i>. If <i>force</i> is FcFalse, then an existing, valid cache file will be used. Otherwise, a new cache will be created by scanning the directory and that returned.</p>
