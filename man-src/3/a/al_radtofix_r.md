---
title: "al_radtofix_r(3)"
name: "al_radtofix_r"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_radtofix_r/"
description: "al_radtofix_r – Allegro 5 API"
---

<p>al_radtofix_r – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const al_fixed al_radtofix_r = (al_fixed)2670177;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This constant gives a ratio which can be used to convert a fixed point number in radians to a fixed point number in binary angle format.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>    al_fixed rad_angle, binary_angle;
    ...
    binary_angle = al_fixmul(rad_angle, radtofix_r);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_fixmul(3alleg5), al_fixtorad_r(3alleg5).</p>
