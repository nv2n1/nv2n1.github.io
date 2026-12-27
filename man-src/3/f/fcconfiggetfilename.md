---
title: "FcConfigGetFilename(3)"
name: "fcconfiggetfilename"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetfilename/"
description: "FcConfigGetFilename – Find a config file"
---

<p>FcConfigGetFilename – Find a config file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcConfigGetFilename (FcConfig *config, const FcChar8 *name);</code></pre><h2>DESCRIPTION</h2>
<p>Given the specified external entity name, return the associated filename. This provides applications a way to convert various configuration file references into filename form.</p>
<p>A null or empty <i>name</i> indicates that the default configuration file should be used; which file this references can be overridden with the FONTCONFIG_FILE environment variable. Next, if the name starts with <i>~</i>, it refers to a file in the current users home directory. Otherwise if the name doesn't start with '/', it refers to a file in the default configuration directory; the built-in default directory can be overridden with the FONTCONFIG_PATH environment variable.</p>
<p>The result of this function is affected by the FONTCONFIG_SYSROOT environment variable or equivalent functionality.</p>
