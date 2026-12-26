---
title: "fccharsetsubtract(3)"
name: "fccharsetsubtract"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetsubtract/"
description: "FcCharSetSubtract – Subtract charsets"
---

<p>FcCharSetSubtract – Subtract charsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcCharSet * FcCharSetSubtract (const FcCharSet *a, const FcCharSet *b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a set including only those chars found in <i>a</i> but not <i>b</i>.</p>
