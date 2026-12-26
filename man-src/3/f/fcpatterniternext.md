---
title: "fcpatterniternext(3)"
name: "fcpatterniternext"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatterniternext/"
description: "FcPatternIterNext -"
---

<p>FcPatternIterNext -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternIterNext (const FcPattern *p, FcPatternIter *iter);</code></pre><h2>DESCRIPTION</h2>
<p>Set <i>iter</i> to point to the next object in <i>p</i> and returns FcTrue if <i>iter</i> has been changed to the next object. returns FcFalse otherwise.</p> <h2>SINCE</h2>
<p>version 2.13.1</p>
