---
title: "fcpatterndestroy(3)"
name: "fcpatterndestroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatterndestroy/"
description: "FcPatternDestroy – Destroy a pattern"
---

<p>FcPatternDestroy – Destroy a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcPatternDestroy (FcPattern *p);</code></pre><h2>DESCRIPTION</h2>
<p>Decrement the pattern reference count. If all references are gone, destroys the pattern, in the process destroying all related values.</p>
