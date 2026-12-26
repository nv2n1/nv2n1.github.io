---
title: "fcpatternitervaluecount(3)"
name: "fcpatternitervaluecount"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternitervaluecount/"
description: "FcPatternIterValueCount – Returns the number of the values which the iterator point to"
---

<p>FcPatternIterValueCount – Returns the number of the values which the iterator point to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
int FcPatternIterValueCount (const FcPattern *p, FcPatternIter *iter);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the number of the values in the object which <i>iter</i> point to. if <i>iter</i> isn't valid, returns 0.</p> <h2>SINCE</h2>
<p>version 2.13.1</p>
