---
title: "fclangsetsubtract(3)"
name: "fclangsetsubtract"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsetsubtract/"
description: "FcLangSetSubtract – Subtract langsets"
---

<p>FcLangSetSubtract – Subtract langsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcLangSet * FcLangSetSubtract (const FcLangSet *ls_a, const FcLangSet *ls_b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a set including only those languages found in <i>ls_a</i> but not in <i>ls_b</i>.</p> <h2>SINCE</h2>
<p>version 2.9.0</p>
