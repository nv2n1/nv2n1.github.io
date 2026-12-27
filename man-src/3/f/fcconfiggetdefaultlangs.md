---
title: "FcConfigGetDefaultLangs(3)"
name: "fcconfiggetdefaultlangs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfiggetdefaultlangs/"
description: "FcConfigGetDefaultLangs – Get the default languages list"
---

<p>FcConfigGetDefaultLangs – Get the default languages list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcStrSet * FcConfigGetDefaultLangs (FcConfig *config);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a string set of the default languages according to the environment variables on the system. This function looks for them in order of FC_LANG, LC_ALL, LC_CTYPE and LANG then. If there are no valid values in those environment variables, &quot;en&quot; will be set as fallback.</p> <h2>SINCE</h2>
<p>version 2.17.0</p>
