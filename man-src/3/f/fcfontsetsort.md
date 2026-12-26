---
title: "fcfontsetsort(3)"
name: "fcfontsetsort"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontsetsort/"
description: "FcFontSetSort – Return list of matching fonts"
---

<p>FcFontSetSort – Return list of matching fonts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcFontSet * FcFontSetSort (FcConfig *config, FcFontSet **sets, int nsets, FcPattern *pattern, FcBool trim, FcCharSet **csp, FcResult *result);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the list of fonts from <i>sets</i> sorted by closeness to <i>pattern</i>. If <i>trim</i> is FcTrue, elements in the list which don't include Unicode coverage not provided by earlier elements in the list are elided. The union of Unicode coverage of all of the fonts is returned in <i>csp</i>, if <i>csp</i> is not NULL. This function should be called only after FcConfigSubstitute and FcDefaultSubstitute have been called for <i>p</i>; otherwise the results will not be correct.</p>
<p>The returned FcFontSet references FcPattern structures which may be shared by the return value from multiple FcFontSort calls, applications cannot modify these patterns. Instead, they should be passed, along with <i>pattern</i> to <b>FcFontRenderPrepare</b> which combines them into a complete pattern.</p>
<p>The FcFontSet returned by FcFontSetSort is destroyed by calling FcFontSetDestroy.</p>
