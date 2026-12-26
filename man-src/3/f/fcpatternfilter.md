---
title: "fcpatternfilter(3)"
name: "fcpatternfilter"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternfilter/"
description: "FcPatternFilter – Filter the objects of pattern"
---

<p>FcPatternFilter – Filter the objects of pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcPattern * FcPatternFilter (FcPattern *p, const FcObjectSet *os);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a new pattern that only has those objects from <i>p</i> that are in <i>os</i>. If <i>os</i> is NULL, a duplicate of <i>p</i> is returned.</p>
