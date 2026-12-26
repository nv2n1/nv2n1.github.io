---
title: "fcconfigsetsysroot(3)"
name: "fcconfigsetsysroot"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigsetsysroot/"
description: "FcConfigSetSysRoot – Set the system root directory"
---

<p>FcConfigSetSysRoot – Set the system root directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcConfigSetSysRoot (FcConfig *config, const FcChar8 *sysroot);</code></pre><h2>DESCRIPTION</h2>
<p>Set 'sysroot' as the system root directory. All file paths used or created with this 'config' (including file properties in patterns) will be considered or made relative to this 'sysroot'. This allows a host to generate caches for targets at build time. This also allows a cache to be re-targeted to a different base directory if 'FcConfigGetSysRoot' is used to resolve file paths. When setting this on the current config this causes changing current config (calls FcConfigSetCurrent()).</p> <h2>SINCE</h2>
<p>version 2.10.92</p>
