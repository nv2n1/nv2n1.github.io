---
title: "al_fixfloor(3)"
name: "al_fixfloor"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixfloor/"
description: "al_fixfloor – Allegro 5 API"
---

<p>al_fixfloor – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_fixfloor(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the greatest integer not greater than x. That is, it rounds towards negative infinity.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>int result;
/* This will put 33 into `result'. */
result = al_fixfloor(al_itofix(100) / 3);
/* And this will round down to 16. */
result = al_fixfloor(al_itofix(100) / 6);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_fixtoi(3alleg5), al_fixceil(3alleg5).</p>
