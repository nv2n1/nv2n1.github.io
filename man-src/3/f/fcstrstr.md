---
title: "fcstrstr(3)"
name: "fcstrstr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrstr/"
description: "FcStrStr – locate UTF-8 substring"
---

<p>FcStrStr – locate UTF-8 substring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar8 * FcStrStr (const FcChar8 *s1, const FcChar8 *s2);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the location of <i>s2</i> in <i>s1</i>. Returns NULL if <i>s2</i> is not present in <i>s1</i>. This test will operate properly with UTF8 encoded strings.</p>
