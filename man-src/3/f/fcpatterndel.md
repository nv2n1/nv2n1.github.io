---
title: "fcpatterndel(3)"
name: "fcpatterndel"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcpatterndel/"
description: "FcPatternDel – Delete a property from a pattern"
---

<p>FcPatternDel – Delete a property from a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcPatternDel (FcPattern *p, const char *object);</code></pre><h2>DESCRIPTION</h2>
<p>Deletes all values associated with the property `object', returning whether the property existed or not.</p>
