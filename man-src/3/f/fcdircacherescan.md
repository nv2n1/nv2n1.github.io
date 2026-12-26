---
title: "fcdircacherescan(3)"
name: "fcdircacherescan"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcdircacherescan/"
description: "FcDirCacheRescan – Re-scan a directory cache"
---

<p>FcDirCacheRescan – Re-scan a directory cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcCache * FcDirCacheRescan (const FcChar8 *dir, FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Re-scan directories only at <i>dir</i> and update the cache. returns NULL if failed.</p> <h2>SINCE</h2>
<p>version 2.11.1</p>
