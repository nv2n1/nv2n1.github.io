---
title: "fcconfiggetconfigdirs(3)"
name: "fcconfiggetconfigdirs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetconfigdirs/"
description: "FcConfigGetConfigDirs – Get config directories"
---

<p>FcConfigGetConfigDirs – Get config directories</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcStrList * FcConfigGetConfigDirs (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the list of font directories specified in the configuration files for <i>config</i>. Does not include any subdirectories. If <i>config</i> is NULL, the current configuration is used.</p>
