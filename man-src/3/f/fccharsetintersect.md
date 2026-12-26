---
title: "fccharsetintersect(3)"
name: "fccharsetintersect"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetintersect/"
description: "FcCharSetIntersect – Intersect charsets"
---

<p>FcCharSetIntersect – Intersect charsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcCharSet * FcCharSetIntersect (const FcCharSet *a, const FcCharSet *b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a set including only those chars found in both <i>a</i> and <i>b</i>.</p>
