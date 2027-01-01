---
title: "al_fixtorad_r(3)"
name: "al_fixtorad_r"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixtorad_r/"
description: "al_fixtorad_r – Allegro 5 API"
---

<p>al_fixtorad_r – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const al_fixed al_fixtorad_r = (al_fixed)1608;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This constant gives a ratio which can be used to convert a fixed point number in binary angle format to a fixed point number in radians.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed rad_angle, binary_angle;
/* Set the binary angle to 90 degrees. */
binary_angle = 64;
/* Now convert to radians (about 1.57). */
rad_angle = al_fixmul(binary_angle, al_fixtorad_r);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_fixmul(3alleg5), al_radtofix_r(3alleg5).</p>
