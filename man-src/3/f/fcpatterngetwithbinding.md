---
title: "fcpatterngetwithbinding(3)"
name: "fcpatterngetwithbinding"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatterngetwithbinding/"
description: "FcPatternGetWithBinding – Return a value with binding from a pattern"
---

<p>FcPatternGetWithBinding – Return a value with binding from a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcResult FcPatternGetWithBinding (FcPattern *p, const char *object, int id, FcValue *v, FcValueBinding *b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns in <i>v</i> the <i>id</i>'th value and <i>b</i> binding for that associated with the property <i>object</i>. The Value returned is not a copy, but rather refers to the data stored within the pattern directly. Applications must not free this value.</p> <h2>SINCE</h2>
<p>version 2.12.5</p>
