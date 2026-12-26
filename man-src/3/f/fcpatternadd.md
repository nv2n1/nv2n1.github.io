---
title: "fcpatternadd(3)"
name: "fcpatternadd"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternadd/"
description: "FcPatternAdd – Add a value to a pattern"
---

<p>FcPatternAdd – Add a value to a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternAdd (FcPattern *p, const char *object, FcValue value, FcBool append);</code></pre><h2>DESCRIPTION</h2>
<p>Adds a single value to the list of values associated with the property named `object<i>. If `append</i> is FcTrue, the value is added at the end of any existing list, otherwise it is inserted at the beginning. `value' is saved (with FcValueSave) when inserted into the pattern so that the library retains no reference to any application-supplied data structure.</p>
