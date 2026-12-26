---
title: "fcconfigappfontadddir(3)"
name: "fcconfigappfontadddir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigappfontadddir/"
description: "FcConfigAppFontAddDir – Add fonts from directory to font database"
---

<p>FcConfigAppFontAddDir – Add fonts from directory to font database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigAppFontAddDir (FcConfig *config, const FcChar8 *dir);</code></pre><h2>DESCRIPTION</h2>
<p>Scans the specified directory for fonts, adding each one found to the application-specific set of fonts. Returns FcFalse if the fonts cannot be added (due to allocation failure). Otherwise returns FcTrue. If <i>config</i> is NULL, the current configuration is used.</p>
