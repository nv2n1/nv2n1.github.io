---
title: "fcstrplus(3)"
name: "fcstrplus"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrplus/"
description: "FcStrPlus – concatenate two strings"
---

<p>FcStrPlus – concatenate two strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrPlus (const FcChar8 *s1, const FcChar8 *s2);</code></pre><h2>DESCRIPTION</h2>
<p>This function allocates new storage and places the concatenation of <i>s1</i> and <i>s2</i> there, returning the new string.</p>
