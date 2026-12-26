---
title: "fcconfigbuildfonts(3)"
name: "fcconfigbuildfonts"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigbuildfonts/"
description: "FcConfigBuildFonts – Build font database"
---

<p>FcConfigBuildFonts – Build font database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigBuildFonts (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Builds the set of available fonts for the given configuration. Note that any changes to the configuration after this call (through <b>FcConfigParseAndLoad</b> or <b>FcConfigParseAndLoadFromMemory</b>) have indeterminate effects. (On the other hand, application fonts can still be modified through <b>FcConfigAppFontAddFile</b>, <b>FcConfigAppFontAddDir</b> and <b>FcConfigAppFontClear</b>). Returns FcFalse if this operation runs out of memory. If <i>config</i> is NULL, the current configuration is used.</p>
