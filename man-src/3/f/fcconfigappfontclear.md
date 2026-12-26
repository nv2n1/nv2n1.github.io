---
title: "fcconfigappfontclear(3)"
name: "fcconfigappfontclear"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigappfontclear/"
description: "FcConfigAppFontClear – Remove all app fonts from font database"
---

<p>FcConfigAppFontClear – Remove all app fonts from font database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcConfigAppFontClear (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Clears the set of application-specific fonts. If <i>config</i> is NULL, the current configuration is used.</p>
