---
title: "al_fixtof(3)"
name: "al_fixtof"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixtof/"
description: "al_fixtof – Allegro 5 API"
---

<p>al_fixtof – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
double al_fixtof(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Converts fixed point to floating point.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>float result;
/* This will put 33.33333 into `result'. */
result = al_fixtof(al_itofix(100) / 3);
/* This will put 16.66666 into `result'. */
result = al_fixtof(al_itofix(100) / 6);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_ftofix(3alleg5), al_itofix(3alleg5), al_fixtoi(3alleg5).</p>
