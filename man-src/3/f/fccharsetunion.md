---
title: "fccharsetunion(3)"
name: "fccharsetunion"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fccharsetunion/"
description: "FcCharSetUnion – Add charsets"
---

<p>FcCharSetUnion – Add charsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcCharSet * FcCharSetUnion (const FcCharSet *a, const FcCharSet *b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a set including only those chars found in either <i>a</i> or <i>b</i>.</p>
