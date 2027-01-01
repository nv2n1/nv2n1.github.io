---
title: "al_fixsub(3)"
name: "al_fixsub"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixsub/"
description: "al_fixsub – Allegro 5 API"
---

<p>al_fixsub – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixsub(al_fixed x, al_fixed y);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Although fixed point numbers can be subtracted with the normal - integer operator, that doesn’t provide any protection against overflow. If overflow is a problem, you should use this function instead. It is slower than using integer operators, but if an overflow occurs it will set Allegro’s errno and clamp the result, rather than just letting it wrap.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed result;
/* This will put 4965 into `result'. */
result = al_fixsub(al_itofix(5000), al_itofix(35));
/* Sets errno and puts -32768 into `result'. */
result = al_fixsub(al_itofix(-31000), al_itofix(3000));
assert(!al_get_errno()); /* This will fail. */
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the clamped result of subtracting y from x, setting Allegro’s errno to ERANGE if there was an overflow.</p> <h2>SEE ALSO</h2>
<p>al_fixadd(3alleg5), al_fixmul(3alleg5), al_fixdiv(3alleg5), al_get_errno(3alleg5).</p>
