---
title: "al_fixsqrt(3)"
name: "al_fixsqrt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixsqrt/"
description: "al_fixsqrt – Allegro 5 API"
---

<p>al_fixsqrt – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixsqrt(al_fixed x)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This finds out the non negative square root of x. If x is negative, Allegro’s errno is set to EDOM and the function returns zero.</p>
