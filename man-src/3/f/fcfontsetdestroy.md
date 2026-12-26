---
title: "fcfontsetdestroy(3)"
name: "fcfontsetdestroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcfontsetdestroy/"
description: "FcFontSetDestroy – Destroy a font set"
---

<p>FcFontSetDestroy – Destroy a font set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcFontSetDestroy (FcFontSet *s);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys a font set. Note that this destroys any referenced patterns as well.</p>
