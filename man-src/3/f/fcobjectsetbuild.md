---
title: "fcobjectsetbuild(3)"
name: "fcobjectsetbuild"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcobjectsetbuild/"
description: "FcObjectSetBuild, FcObjectSetVaBuild, FcObjectSetVapBuild – Build object set from args"
---

<p>FcObjectSetBuild, FcObjectSetVaBuild, FcObjectSetVapBuild – Build object set from args</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcObjectSet * FcObjectSetBuild (const char *first, ...);
FcObjectSet * FcObjectSetVaBuild (const char *first, va_list va);
void FcObjectSetVapBuild (FcObjectSet *result, const char *first, va_list va);</code></pre><h2>DESCRIPTION</h2>
<p>These build an object set from a null-terminated list of property names. FcObjectSetVapBuild is a macro version of FcObjectSetVaBuild which returns the result in the <i>result</i> variable directly.</p>
