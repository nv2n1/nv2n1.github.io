---
title: "fcconfiggetcache(3)"
name: "fcconfiggetcache"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetcache/"
description: "FcConfigGetCache – DEPRECATED used to return per-user cache filename"
---

<p>FcConfigGetCache – DEPRECATED used to return per-user cache filename</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcConfigGetCache (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>With fontconfig no longer using per-user cache files, this function now simply returns NULL to indicate that no per-user file exists.</p>
