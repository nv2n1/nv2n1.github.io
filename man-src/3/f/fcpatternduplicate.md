---
title: "fcpatternduplicate(3)"
name: "fcpatternduplicate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternduplicate/"
description: "FcPatternDuplicate – Copy a pattern"
---

<p>FcPatternDuplicate – Copy a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcPattern * FcPatternDuplicate (const FcPattern *p);</code></pre><h2>DESCRIPTION</h2>
<p>Copy a pattern, returning a new pattern that matches <i>p</i>. Each pattern may be modified without affecting the other.</p>
