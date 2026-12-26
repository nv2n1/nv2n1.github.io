---
title: "fcconfiggetfontdirs(3)"
name: "fcconfiggetfontdirs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetfontdirs/"
description: "FcConfigGetFontDirs – Get font directories"
---

<p>FcConfigGetFontDirs – Get font directories</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcStrList * FcConfigGetFontDirs (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the list of font directories in <i>config</i>. This includes the configured font directories along with any directories below those in the filesystem. If <i>config</i> is NULL, the current configuration is used.</p>
