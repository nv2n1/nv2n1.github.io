---
title: "fcpatterniterisvalid(3)"
name: "fcpatterniterisvalid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatterniterisvalid/"
description: "FcPatternIterIsValid – Check whether the iterator is valid or not"
---

<p>FcPatternIterIsValid – Check whether the iterator is valid or not</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternIterIsValid (const FcPattern *p, FcPatternIter :iter);</code></pre><h2>DESCRIPTION</h2>
<p>Returns FcTrue if <i>iter</i> point to the valid entry in <i>p</i>. returns FcFalse otherwise.</p> <h2>SINCE</h2>
<p>version 2.13.1</p>
