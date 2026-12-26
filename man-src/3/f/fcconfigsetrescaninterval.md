---
title: "fcconfigsetrescaninterval(3)"
name: "fcconfigsetrescaninterval"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigsetrescaninterval/"
description: "FcConfigSetRescanInterval – Set config rescan interval"
---

<p>FcConfigSetRescanInterval – Set config rescan interval</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigSetRescanInterval (FcConfig *config, int rescanInterval);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the rescan interval. Returns FcFalse if the interval cannot be set (due to allocation failure). Otherwise returns FcTrue. An interval setting of zero disables automatic checks. If <i>config</i> is NULL, the current configuration is used.</p>
