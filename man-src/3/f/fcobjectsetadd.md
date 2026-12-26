---
title: "fcobjectsetadd(3)"
name: "fcobjectsetadd"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcobjectsetadd/"
description: "FcObjectSetAdd – Add to an object set"
---

<p>FcObjectSetAdd – Add to an object set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcObjectSetAdd (FcObjectSet *os, const char *object);</code></pre><h2>DESCRIPTION</h2>
<p>Adds a property name to the set. Returns FcFalse if the property name cannot be inserted into the set (due to allocation failure). Otherwise returns FcTrue.</p>
