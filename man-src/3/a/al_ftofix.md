---
title: "al_ftofix(3)"
name: "al_ftofix"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ftofix/"
description: "al_ftofix – Allegro 5 API"
---

<p>al_ftofix – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_ftofix(double x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Converts a floating point value to fixed point. Unlike al_itofix(3alleg5), this function clamps values which could overflow the type conversion, setting Allegro’s errno to ERANGE in the process if this happens.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed number;
number = al_itofix(-40000);
assert(al_fixfloor(number) == -32768);
number = al_itofix(64000);
assert(al_fixfloor(number) == 32767);
assert(!al_get_errno()); /* This will fail. */
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the value of the floating point value converted to fixed point clamping overflows (and setting Allegro’s errno).</p> <h2>SEE ALSO</h2>
<p>al_fixtof(3alleg5), al_itofix(3alleg5), al_fixtoi(3alleg5), al_get_errno(3alleg5)</p>
