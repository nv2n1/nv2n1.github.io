---
title: "al_fixceil(3)"
name: "al_fixceil"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixceil/"
description: "al_fixceil – Allegro 5 API"
---

<p>al_fixceil – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_fixceil(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the smallest integer not less than x. That is, it rounds towards positive infinity.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>int result;
/* This will put 34 into `result'. */
result = al_fixceil(al_itofix(100) / 3);
/* This will round up to 17. */
result = al_fixceil(al_itofix(100) / 6);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_fixtoi(3alleg5), al_fixfloor(3alleg5).</p>
