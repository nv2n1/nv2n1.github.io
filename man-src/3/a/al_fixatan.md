---
title: "al_fixatan(3)"
name: "al_fixatan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixatan/"
description: "al_fixatan – Allegro 5 API"
---

<p>al_fixatan – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixatan(al_fixed x)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function finds the inverse tangent of a value using a lookup table. The input must be a fixed point value. The inverse tangent is the value whose tangent is x.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed result;
/* Sets result to binary angle 13. */
result = al_fixatan(al_ftofix(0.326));
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the inverse tangent of a fixed point value, measured as a fixed point binary format angle.</p>
