---
title: "fcpatternremove(3)"
name: "fcpatternremove"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternremove/"
description: "FcPatternRemove – Remove one object of the specified type from the pattern"
---

<p>FcPatternRemove – Remove one object of the specified type from the pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternRemove (FcPattern *p, const char *object, int id);</code></pre><h2>DESCRIPTION</h2>
<p>Removes the value associated with the property `object' at position `id', returning whether the property existed and had a value at that position or not.</p>
