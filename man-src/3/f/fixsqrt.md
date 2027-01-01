---
title: "fixsqrt(3)"
name: "fixsqrt"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixsqrt/"
description: "fixsqrt – Fixed point square root. Allegro game programming library."
---

<p>fixsqrt – Fixed point square root. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixsqrt(fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>This finds out the non negative square root of `x'. If `x' is negative, `errno' is set to EDOM and the function returns zero.</p>
 <h2>SEE ALSO</h2>
<p>, <b>exfixed</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exspline</b>(3alleg4)</p>
