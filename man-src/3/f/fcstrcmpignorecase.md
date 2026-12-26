---
title: "fcstrcmpignorecase(3)"
name: "fcstrcmpignorecase"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrcmpignorecase/"
description: "FcStrCmpIgnoreCase – compare UTF-8 strings ignoring case"
---

<p>FcStrCmpIgnoreCase – compare UTF-8 strings ignoring case</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
int FcStrCmpIgnoreCase (const FcChar8 *s1, const FcChar8 *s2);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the usual &lt;0, 0, &gt;0 result of comparing <i>s1</i> and <i>s2</i>. This test is case-insensitive for all proper UTF-8 encoded strings.</p>
