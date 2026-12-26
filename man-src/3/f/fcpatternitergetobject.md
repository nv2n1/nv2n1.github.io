---
title: "fcpatternitergetobject(3)"
name: "fcpatternitergetobject"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternitergetobject/"
description: "FcPatternIterGetObject – Returns an object name which the iterator point to"
---

<p>FcPatternIterGetObject – Returns an object name which the iterator point to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
const char * FcPatternIterGetObject (const FcPattern *p, FcPatternIter *iter);</code></pre><h2>DESCRIPTION</h2>
<p>Returns an object name in <i>p</i> which <i>iter</i> point to. returns NULL if <i>iter</i> isn't valid.</p> <h2>SINCE</h2>
<p>version 2.13.1</p>
