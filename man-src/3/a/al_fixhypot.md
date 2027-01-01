---
title: "al_fixhypot(3)"
name: "al_fixhypot"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixhypot/"
description: "al_fixhypot – Allegro 5 API"
---

<p>al_fixhypot – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixhypot(al_fixed x, al_fixed y)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Fixed point hypotenuse (returns the square root of x*x + y*y). This should be better than calculating the formula yourself manually, since the error is much smaller.</p>
