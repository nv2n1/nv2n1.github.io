---
title: "fcfontsetadd(3)"
name: "fcfontsetadd"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontsetadd/"
description: "FcFontSetAdd – Add to a font set"
---

<p>FcFontSetAdd – Add to a font set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcFontSetAdd (FcFontSet *s, FcPattern *font);</code></pre><h2>DESCRIPTION</h2>
<p>Adds a pattern to a font set. Note that the pattern is not copied before being inserted into the set. Returns FcFalse if the pattern cannot be inserted into the set (due to allocation failure). Otherwise returns FcTrue.</p>
