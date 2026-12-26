---
title: "fcvaluedestroy(3)"
name: "fcvaluedestroy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcvaluedestroy/"
description: "FcValueDestroy – Free a value"
---

<p>FcValueDestroy – Free a value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcValueDestroy (FcValue v);</code></pre><h2>DESCRIPTION</h2>
<p>Frees any memory referenced by <i>v</i>. Values of type FcTypeString, FcTypeMatrix and FcTypeCharSet reference memory, the other types do not.</p>
