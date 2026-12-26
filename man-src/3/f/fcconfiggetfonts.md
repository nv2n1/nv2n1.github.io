---
title: "fcconfiggetfonts(3)"
name: "fcconfiggetfonts"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetfonts/"
description: "FcConfigGetFonts – Get config font set"
---

<p>FcConfigGetFonts – Get config font set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcFontSet * FcConfigGetFonts (FcConfig *config, FcSetName set);</code></pre><h2>DESCRIPTION</h2>
<p>Returns one of the two sets of fonts from the configuration as specified by <i>set</i>. This font set is owned by the library and must not be modified or freed. If <i>config</i> is NULL, the current configuration is used.</p>
<p>This function isn't MT-safe. <b>FcConfigReference</b> must be called before using this and then <b>FcConfigDestroy</b> when the return value is no longer referenced.</p>
