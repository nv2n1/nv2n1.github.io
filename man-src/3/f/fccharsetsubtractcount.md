---
title: "fccharsetsubtractcount(3)"
name: "fccharsetsubtractcount"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetsubtractcount/"
description: "FcCharSetSubtractCount – Subtract and count charsets"
---

<p>FcCharSetSubtractCount – Subtract and count charsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcChar32 FcCharSetSubtractCount (const FcCharSet *a, const FcCharSet *b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the number of chars that are in <i>a</i> but not in <i>b</i>.</p>
