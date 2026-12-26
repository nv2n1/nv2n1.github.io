---
title: "fcfontsetmatch(3)"
name: "fcfontsetmatch"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontsetmatch/"
description: "FcFontSetMatch – Return the best font from a set of font sets"
---

<p>FcFontSetMatch – Return the best font from a set of font sets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcPattern * FcFontSetMatch (FcConfig *config, FcFontSet **sets, int nsets, FcPattern *pattern, FcResult *result);</code></pre><h2>DESCRIPTION</h2>
<p>Finds the font in <i>sets</i> most closely matching <i>pattern</i> and returns the result of <b>FcFontRenderPrepare</b> for that font and the provided pattern. This function should be called only after <b>FcConfigSubstitute</b> and <b>FcDefaultSubstitute</b> have been called for <i>pattern</i>; otherwise the results will not be correct. If <i>config</i> is NULL, the current configuration is used. Returns NULL if an error occurs during this process.</p>
