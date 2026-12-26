---
title: "fcpatternitergetvalue(3)"
name: "fcpatternitergetvalue"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternitergetvalue/"
description: "FcPatternIterGetValue – Returns a value which the iterator point to"
---

<p>FcPatternIterGetValue – Returns a value which the iterator point to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcResult FcPatternIterGetValue (const FcPattern *p, FcPatternIter *iter, int id, FcValue *v, FcValueBinding *b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns in <i>v</i> the <i>id</i>'th value which <i>iter</i> point to. also binding to <i>b</i> if given. The value returned is not a copy, but rather refers to the data stored within the pattern directly. Applications must not free this value.</p> <h2>SINCE</h2>
<p>version 2.13.1</p>
