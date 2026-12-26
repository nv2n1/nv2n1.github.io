---
title: "fcconfiggetcachedirs(3)"
name: "fcconfiggetcachedirs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetcachedirs/"
description: "FcConfigGetCacheDirs – return the list of directories searched for cache files"
---

<p>FcConfigGetCacheDirs – return the list of directories searched for cache files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcStrList * FcConfigGetCacheDirs (const FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p><b>FcConfigGetCacheDirs</b> returns a string list containing all of the directories that fontconfig will search when attempting to load a cache file for a font directory. If <i>config</i> is NULL, the current configuration is used.</p>
