---
title: "fcstrfree(3)"
name: "fcstrfree"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrfree/"
description: "FcStrFree – free a string"
---

<p>FcStrFree – free a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
void FcStrFree (FcChar8 *s);</code></pre><h2>DESCRIPTION</h2>
<p>This is just a wrapper around <a href="/docs/linux/man/3-free/">free</a>(3) which helps track memory usage of strings within the fontconfig library.</p>
