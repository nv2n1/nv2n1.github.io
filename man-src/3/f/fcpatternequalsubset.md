---
title: "fcpatternequalsubset(3)"
name: "fcpatternequalsubset"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternequalsubset/"
description: "FcPatternEqualSubset – Compare portions of patterns"
---

<p>FcPatternEqualSubset – Compare portions of patterns</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternEqualSubset (const FcPattern *pa, const FcPattern *pb, const FcObjectSet *os);</code></pre><h2>DESCRIPTION</h2>
<p>Returns whether <i>pa</i> and <i>pb</i> have exactly the same values for all of the objects in <i>os</i>.</p>
