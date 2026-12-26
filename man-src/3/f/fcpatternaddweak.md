---
title: "fcpatternaddweak(3)"
name: "fcpatternaddweak"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatternaddweak/"
description: "FcPatternAddWeak – Add a value to a pattern with weak binding"
---

<p>FcPatternAddWeak – Add a value to a pattern with weak binding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternAddWeak (FcPattern *p, const char *object, FcValue value, FcBool append);</code></pre><h2>DESCRIPTION</h2>
<p>FcPatternAddWeak is essentially the same as FcPatternAdd except that any values added to the list have binding <i>weak</i> instead of <i>strong</i>.</p>
