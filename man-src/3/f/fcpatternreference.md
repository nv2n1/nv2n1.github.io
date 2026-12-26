---
title: "fcpatternreference(3)"
name: "fcpatternreference"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternreference/"
description: "FcPatternReference – Increment pattern reference count"
---

<p>FcPatternReference – Increment pattern reference count</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcPatternReference (FcPattern *p);</code></pre><h2>DESCRIPTION</h2>
<p>Add another reference to <i>p</i>. Patterns are freed only when the reference count reaches zero.</p>
