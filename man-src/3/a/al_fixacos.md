---
title: "al_fixacos(3)"
name: "al_fixacos"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixacos/"
description: "al_fixacos – Allegro 5 API"
---

<p>al_fixacos – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixacos(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function finds the inverse cosine of a value using a lookup table. The input must be a fixed point value. The inverse cosine is defined only in the domain from -1 to 1. Outside of this input range, the function will set Allegro’s errno to EDOM and return zero.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed result;
/* Sets result to binary angle 128. */
result = al_fixacos(al_itofix(-1));
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the inverse sine of a fixed point value, measured as fixed point binary format angle, or zero if the input was out of range. All return values of this function will be in the range 0 to 128.</p>
