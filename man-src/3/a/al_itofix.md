---
title: "al_itofix(3)"
name: "al_itofix"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_itofix/"
description: "al_itofix – Allegro 5 API"
---

<p>al_itofix – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_itofix(int x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Converts an integer to fixed point. This is the same thing as x&lt;&lt;16. Remember that overflows (trying to convert an integer greater than 32767) and underflows (trying to convert an integer lesser than -32768) are not detected even in debug builds! The values simply “wrap around”.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed number;
/* This conversion is OK. */
number = al_itofix(100);
assert(al_fixtoi(number) == 100);
number = al_itofix(64000);
/* This check will fail in debug builds. */
assert(al_fixtoi(number) == 64000);
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the value of the integer converted to fixed point ignoring overflows.</p> <h2>SEE ALSO</h2>
<p>al_fixtoi(3alleg5), al_ftofix(3alleg5), al_fixtof(3alleg5).</p>
