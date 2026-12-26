---
title: "fcstrsetaddfilename(3)"
name: "fcstrsetaddfilename"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrsetaddfilename/"
description: "FcStrSetAddFilename – add a filename to a string set"
---

<p>FcStrSetAddFilename – add a filename to a string set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcStrSetAddFilename (FcStrSet *set, const FcChar8 *s);</code></pre><h2>DESCRIPTION</h2>
<p>Adds a copy <i>s</i> to <i>set</i>, The copy is created with FcStrCopyFilename so that leading '~' values are replaced with the value of the HOME environment variable.</p>
