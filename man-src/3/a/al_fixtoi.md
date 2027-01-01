---
title: "al_fixtoi(3)"
name: "al_fixtoi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixtoi/"
description: "al_fixtoi – Allegro 5 API"
---

<p>al_fixtoi – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_fixtoi(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Converts fixed point to integer, rounding as required to the nearest integer.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>int result;
/* This will put 33 into `result'. */
result = al_fixtoi(al_itofix(100) / 3);
/* But this will round up to 17. */
result = al_fixtoi(al_itofix(100) / 6);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_itofix(3alleg5), al_ftofix(3alleg5), al_fixtof(3alleg5), al_fixfloor(3alleg5), al_fixceil(3alleg5).</p>
