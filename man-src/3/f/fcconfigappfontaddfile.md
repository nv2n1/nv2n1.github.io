---
title: "fcconfigappfontaddfile(3)"
name: "fcconfigappfontaddfile"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigappfontaddfile/"
description: "FcConfigAppFontAddFile – Add font file to font database"
---

<p>FcConfigAppFontAddFile – Add font file to font database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigAppFontAddFile (FcConfig *config, const FcChar8 *file);</code></pre><h2>DESCRIPTION</h2>
<p>Adds an application-specific font to the configuration. Returns FcFalse if the fonts cannot be added (due to allocation failure or no fonts found). Otherwise returns FcTrue. If <i>config</i> is NULL, the current configuration is used.</p>
