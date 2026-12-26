---
title: "fcpatterniterstart(3)"
name: "fcpatterniterstart"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatterniterstart/"
description: "FcPatternIterStart – Initialize the iterator with the first iterator in the pattern"
---

<p>FcPatternIterStart – Initialize the iterator with the first iterator in the pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcPatternIterStart (const FcPattern *p, FcPatternIter *iter);</code></pre><h2>DESCRIPTION</h2>
<p>Initialize <i>iter</i> with the first iterator in <i>p</i>. If there are no objects in <i>p</i>, <i>iter</i> will not have any valid data.</p> <h2>SINCE</h2>
<p>version 2.13.1</p>
