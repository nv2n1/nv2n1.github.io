---
title: "al_fixtan(3)"
name: "al_fixtan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixtan/"
description: "al_fixtan – Allegro 5 API"
---

<p>al_fixtan – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixtan(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function finds the tangent of a value using a lookup table. The input value must be a fixed point binary angle.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed angle, res_a, res_b;
float dif;
angle = al_itofix(37);
/* Prove that tan(angle) == sin(angle) / cos(angle). */
res_a = al_fixdiv(al_fixsin(angle), al_fixcos(angle));
res_b = al_fixtan(angle);
dif = al_fixtof(al_fixsub(res_a, res_b));
printf(&quot;Precision error: %f\n&quot;, dif);
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the tangent of a fixed point binary format angle as a fixed point value.</p>
