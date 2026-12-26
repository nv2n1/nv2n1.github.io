---
title: "fccachecopyset(3)"
name: "fccachecopyset"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccachecopyset/"
description: "FcCacheCopySet – Returns a copy of the fontset from cache"
---

<p>FcCacheCopySet – Returns a copy of the fontset from cache</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcFontSet * FcCacheCopySet (const FcCache *cache);</code></pre><h2>DESCRIPTION</h2>
<p>The returned fontset contains each of the font patterns from <i>cache</i>. This fontset may be modified, but the patterns from the cache are read-only.</p>
