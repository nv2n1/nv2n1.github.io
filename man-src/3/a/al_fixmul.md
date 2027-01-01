---
title: "al_fixmul(3)"
name: "al_fixmul"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixmul/"
description: "al_fixmul – Allegro 5 API"
---

<p>al_fixmul – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixmul(al_fixed x, al_fixed y);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A fixed point value can be multiplied or divided by an integer with the normal * and / operators. To multiply two fixed point values, though, you must use this function.</p>
<p>If an overflow occurs, Allegro’s errno will be set and the maximum possible value will be returned, but errno is not cleared if the operation is successful. This means that if you are going to test for overflow you should call al_set_errno(0) before calling al_fixmul(3alleg5).</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed result;
/* This will put 30000 into `result'. */
result = al_fixmul(al_itofix(10), al_itofix(3000));
/* But this overflows, and sets errno. */
result = al_fixmul(al_itofix(100), al_itofix(3000));
assert(!al_get_errno());
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the clamped result of multiplying x by y, setting Allegro’s errno to ERANGE if there was an overflow.</p> <h2>SEE ALSO</h2>
<p>al_fixadd(3alleg5), al_fixsub(3alleg5), al_fixdiv(3alleg5), al_get_errno(3alleg5).</p>
