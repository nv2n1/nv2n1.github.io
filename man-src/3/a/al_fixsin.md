---
title: "al_fixsin(3)"
name: "al_fixsin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixsin/"
description: "al_fixsin – Allegro 5 API"
---

<p>al_fixsin – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixsin(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function finds the sine of a value using a lookup table. The input value must be a fixed point binary angle.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed angle;
int result;
/* Set the binary angle to 90 degrees. */
angle = al_itofix(64);
/* The sine of 90 degrees is one. */
result = al_fixtoi(al_fixsin(angle));
assert(result == 1);
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the sine of a fixed point binary format angle as a fixed point value.</p>
