---
title: "fixhypot(3)"
name: "fixhypot"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixhypot/"
description: "fixhypot – Fixed point hypotenuse. Allegro game programming library."
---

<p>fixhypot – Fixed point hypotenuse. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixhypot(fixed x, fixed y);</code></pre><h2>DESCRIPTION</h2>
<p>Fixed point hypotenuse (returns the square root of `x*x + y*y'). This should be better than calculating the formula yourself manually, since the error is much smaller.</p>
