---
title: "fcconfiggetsysroot(3)"
name: "fcconfiggetsysroot"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetsysroot/"
description: "FcConfigGetSysRoot – Obtain the system root directory"
---

<p>FcConfigGetSysRoot – Obtain the system root directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
const FcChar8 * FcConfigGetSysRoot (const FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Obtains the system root directory in 'config' if available. All files (including file properties in patterns) obtained from this 'config' are relative to this system root directory.</p>
<p>This function isn't MT-safe. <b>FcConfigReference</b> must be called before using this and then <b>FcConfigDestroy</b> when the return value is no longer referenced.</p> <h2>SINCE</h2>
<p>version 2.10.92</p>
