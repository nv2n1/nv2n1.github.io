---
title: "fcconfigparseandloadfrommemory(3)"
name: "fcconfigparseandloadfrommemory"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigparseandloadfrommemory/"
description: "FcConfigParseAndLoadFromMemory – load a configuration from memory"
---

<p>FcConfigParseAndLoadFromMemory – load a configuration from memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigParseAndLoadFromMemory (FcConfig *config, const FcChar8 *buffer, FcBool complain);</code></pre><h2>DESCRIPTION</h2>
<p>Walks the configuration in 'memory' and constructs the internal representation in 'config'. Any includes files referenced from within 'memory' will be loaded and dparsed. If 'complain' is FcFalse, no warning will be displayed if 'file' does not exist. Error and warning messages will be output to stderr. Returns FcFalse if fsome error occurred while loading the file, either a parse error, semantic error or allocation failure. Otherwise returns FcTrue. After all configuration files / strings have been loaded, with <b>FcConfigParseAndLoad</b> and/or <b>FcConfigParseAndLoadFromMemory</b>, call <b>FcConfigBuildFonts</b> to build the font database.</p> <h2>SINCE</h2>
<p>version 2.12.5</p>
