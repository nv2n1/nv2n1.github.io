---
title: "fcpatternhash(3)"
name: "fcpatternhash"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternhash/"
description: "FcPatternHash – Compute a pattern hash value"
---

<p>FcPatternHash – Compute a pattern hash value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar32 FcPatternHash (const FcPattern *p);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a 32-bit number which is the same for any two patterns which are equal.</p>
