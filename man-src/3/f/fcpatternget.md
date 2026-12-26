---
title: "fcpatternget(3)"
name: "fcpatternget"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternget/"
description: "FcPatternGet – Return a value from a pattern"
---

<p>FcPatternGet – Return a value from a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcResult FcPatternGet (FcPattern *p, const char *object, int id, FcValue *v);</code></pre><h2>DESCRIPTION</h2>
<p>Returns in <i>v</i> the <i>id</i>'th value associated with the property <i>object</i>. The value returned is not a copy, but rather refers to the data stored within the pattern directly. Applications must not free this value.</p>
