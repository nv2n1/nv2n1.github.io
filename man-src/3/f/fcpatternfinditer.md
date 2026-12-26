---
title: "fcpatternfinditer(3)"
name: "fcpatternfinditer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternfinditer/"
description: "FcPatternFindIter – Set the iterator to point to the object in the pattern"
---

<p>FcPatternFindIter – Set the iterator to point to the object in the pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternFindIter (const FcPattern *p, FcPatternIter *iter, const char *object);</code></pre><h2>DESCRIPTION</h2>
<p>Set <i>iter</i> to point to <i>object</i> in <i>p</i> if any and returns FcTrue. returns FcFalse otherwise.</p> <h2>SINCE</h2>
<p>version 2.13.1</p>
