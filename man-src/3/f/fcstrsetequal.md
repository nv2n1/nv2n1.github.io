---
title: "fcstrsetequal(3)"
name: "fcstrsetequal"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcstrsetequal/"
description: "FcStrSetEqual – check sets for equality"
---

<p>FcStrSetEqual – check sets for equality</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcStrSetEqual (FcStrSet *set_a, FcStrSet *set_b);</code></pre><h2>DESCRIPTION</h2>
<p>Returns whether <i>set_a</i> contains precisely the same strings as <i>set_b</i>. Ordering of strings within the two sets is not considered.</p>
