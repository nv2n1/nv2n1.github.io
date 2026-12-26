---
title: "fcfontsetsortdestroy(3)"
name: "fcfontsetsortdestroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontsetsortdestroy/"
description: "FcFontSetSortDestroy – DEPRECATED destroy a font set"
---

<p>FcFontSetSortDestroy – DEPRECATED destroy a font set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcFontSetSortDestroy (FcFontSet *set);</code></pre><h2>DESCRIPTION</h2>
<p>This function is DEPRECATED. <b>FcFontSetSortDestroy</b> destroys <i>set</i> by calling <b>FcFontSetDestroy</b>. Applications should use <b>FcFontSetDestroy</b> directly instead.</p>
