---
title: "al_fixasin(3)"
name: "al_fixasin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixasin/"
description: "al_fixasin – Allegro 5 API"
---

<p>al_fixasin – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixasin(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function finds the inverse sine of a value using a lookup table. The input value must be a fixed point value. The inverse sine is defined only in the domain from -1 to 1. Outside of this input range, the function will set Allegro’s errno to EDOM and return zero.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>float angle;
al_fixed val;
/* Sets `val' to a right binary angle (64). */
val = al_fixasin(al_itofix(1));
/* Sets `angle' to 0.2405. */
angle = al_fixtof(al_fixmul(al_fixasin(al_ftofix(0.238)), al_fixtorad_r));
/* This will trigger the assert. */
val = al_fixasin(al_ftofix(-1.09));
assert(!al_get_errno());
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the inverse sine of a fixed point value, measured as fixed point binary format angle, or zero if the input was out of the range. All return values of this function will be in the range -64 to 64.</p>
