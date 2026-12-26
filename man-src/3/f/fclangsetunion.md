---
title: "fclangsetunion(3)"
name: "fclangsetunion"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsetunion/"
description: "FcLangSetUnion – Add langsets"
---

<p>FcLangSetUnion – Add langsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcLangSet * FcLangSetUnion (const FcLangSet *ls_a, const FcLangSet *ls_b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a set including only those languages found in either <i>ls_a</i> or <i>ls_b</i>.</p> <h2>SINCE</h2>
<p>version 2.9.0</p>
