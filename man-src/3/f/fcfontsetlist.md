---
title: "fcfontsetlist(3)"
name: "fcfontsetlist"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontsetlist/"
description: "FcFontSetList – List fonts from a set of font sets"
---

<p>FcFontSetList – List fonts from a set of font sets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcFontSet * FcFontSetList (FcConfig *config, FcFontSet **sets, int nsets, FcPattern *pattern, FcObjectSet *object_set);</code></pre><h2>DESCRIPTION</h2>
<p>Selects fonts matching <i>pattern</i> from <i>sets</i>, creates patterns from those fonts containing only the objects in <i>object_set</i> and returns the set of unique such patterns. If <i>config</i> is NULL, the default configuration is checked to be up to date, and used.</p>
