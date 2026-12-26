---
title: "fcconfigparseandload(3)"
name: "fcconfigparseandload"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigparseandload/"
description: "FcConfigParseAndLoad – load a configuration file"
---

<p>FcConfigParseAndLoad – load a configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigParseAndLoad (FcConfig *config, const FcChar8 *file, FcBool complain);</code></pre><h2>DESCRIPTION</h2>
<p>Walks the configuration in 'file' and constructs the internal representation in 'config'. Any include files referenced from within 'file' will be loaded and parsed. If 'complain' is FcFalse, no warning will be displayed if 'file' does not exist. Error and warning messages will be output to stderr. Returns FcFalse if some error occurred while loading the file, either a parse error, semantic error or allocation failure. Otherwise returns FcTrue. After all configuration files / strings have been loaded, with <b>FcConfigParseAndLoad</b> and/or <b>FcConfigParseAndLoadFromMemory</b>, call <b>FcConfigBuildFonts</b> to build the font database.</p>
