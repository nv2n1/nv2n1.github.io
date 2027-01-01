---
title: "al_fixcos(3)"
name: "al_fixcos"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fixcos/"
description: "al_fixcos – Allegro 5 API"
---

<p>al_fixcos – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
al_fixed al_fixcos(al_fixed x);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function finds the cosine of a value using a lookup table. The input value must be a fixed point binary angle.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>al_fixed angle;
float result;
/* Set the binary angle to 45 degrees. */
angle = al_itofix(32);
/* The cosine of 45 degrees is about 0.7071. */
result = al_fixtof(al_fixcos(angle));
assert(result &gt; 0.7 &amp;&amp; result &lt; 0.71);
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the cosine of a fixed point binary format angle as a fixed point value.</p>
