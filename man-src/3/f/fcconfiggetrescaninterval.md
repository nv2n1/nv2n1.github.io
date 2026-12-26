---
title: "fcconfiggetrescaninterval(3)"
name: "fcconfiggetrescaninterval"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetrescaninterval/"
description: "FcConfigGetRescanInterval – Get config rescan interval"
---

<p>FcConfigGetRescanInterval – Get config rescan interval</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
int FcConfigGetRescanInterval (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the interval between automatic checks of the configuration (in seconds) specified in <i>config</i>. The configuration is checked during a call to FcFontList when this interval has passed since the last check. An interval setting of zero disables automatic checks. If <i>config</i> is NULL, the current configuration is used.</p>
