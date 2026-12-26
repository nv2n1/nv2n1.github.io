---
title: "fcconfiggetconfigfiles(3)"
name: "fcconfiggetconfigfiles"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetconfigfiles/"
description: "FcConfigGetConfigFiles – Get config files"
---

<p>FcConfigGetConfigFiles – Get config files</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcStrList * FcConfigGetConfigFiles (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the list of known configuration files used to generate <i>config</i>. If <i>config</i> is NULL, the current configuration is used.</p>
