---
title: "fcfontmatch(3)"
name: "fcfontmatch"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontmatch/"
description: "FcFontMatch – Return best font"
---

<p>FcFontMatch – Return best font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcPattern * FcFontMatch (FcConfig *config, FcPattern *p, FcResult *result);</code></pre><h2>DESCRIPTION</h2>
<p>Finds the font in <i>sets</i> most closely matching <i>pattern</i> and returns the result of <b>FcFontRenderPrepare</b> for that font and the provided pattern. This function should be called only after <b>FcConfigSubstitute</b> and <b>FcDefaultSubstitute</b> have been called for <i>p</i>; otherwise the results will not be correct. If <i>config</i> is NULL, the current configuration is used.</p>
