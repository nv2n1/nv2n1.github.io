---
title: "fcfontlist(3)"
name: "fcfontlist"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontlist/"
description: "FcFontList – List fonts"
---

<p>FcFontList – List fonts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcFontSet * FcFontList (FcConfig *config, FcPattern *p, FcObjectSet *os);</code></pre><h2>DESCRIPTION</h2>
<p>Selects fonts matching <i>p</i>, creates patterns from those fonts containing only the objects in <i>os</i> and returns the set of unique such patterns. If <i>config</i> is NULL, the default configuration is checked to be up to date, and used.</p>
