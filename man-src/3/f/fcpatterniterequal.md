---
title: "fcpatterniterequal(3)"
name: "fcpatterniterequal"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatterniterequal/"
description: "FcPatternIterEqual – Compare iterators"
---

<p>FcPatternIterEqual – Compare iterators</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternIterEqual (const FcPattern *p1, FcPatternIter *i1, const FcPattern *p2, FcPatternIter *i2);</code></pre><h2>DESCRIPTION</h2>
<p>Return FcTrue if both <i>i1</i> and <i>i2</i> point to same object and contains same values. return FcFalse otherwise.</p> <h2>SINCE</h2>
<p>version 2.13.1</p>
