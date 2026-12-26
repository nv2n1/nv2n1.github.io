---
title: "fccharsetintersectcount(3)"
name: "fccharsetintersectcount"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetintersectcount/"
description: "FcCharSetIntersectCount – Intersect and count charsets"
---

<p>FcCharSetIntersectCount – Intersect and count charsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar32 FcCharSetIntersectCount (const FcCharSet *a, const FcCharSet *b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the number of chars that are in both <i>a</i> and <i>b</i>.</p>
