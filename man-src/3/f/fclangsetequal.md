---
title: "fclangsetequal(3)"
name: "fclangsetequal"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fclangsetequal/"
description: "FcLangSetEqual – test for matching langsets"
---

<p>FcLangSetEqual – test for matching langsets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcLangSetEqual (const FcLangSet *ls_a, const FcLangSet *ls_b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns FcTrue if and only if <i>ls_a</i> supports precisely the same language and territory combinations as <i>ls_b</i>.</p>
