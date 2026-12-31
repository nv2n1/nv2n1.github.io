---

title: "fixatan2(3)"
name: "fixatan2"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixatan2/"
description: "fixatan2 – Fixed point version of the libc atan2() routine. Allegro game programming library."
---

<p>fixatan2 – Fixed point version of the libc atan2() routine. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixatan2(fixed y, fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>This is a fixed point version of the libc atan2() routine. It computes the arc tangent of `y / x', but the signs of both arguments are used to determine the quadrant of the result, and `x' is permitted to be zero. This function is useful to convert Cartesian coordinates to polar coordinates. Example:</p>

<pre>   fixed result;
   
   /* Sets `result' to binary angle 64. */
   result = fixatan2(itofix(1), 0);
   /* Sets `result' to binary angle -109. */
   result = fixatan2(itofix(-1), itofix(-2));
   /* Fails the assert. */
   result = fixatan2(0, 0);
   ASSERT(!errno);</pre> <h2>RETURN VALUE</h2>
<p>Returns the arc tangent of `y / x' in fixed point binary format angle, from `-128' to `128'. If both `x' and `y' are zero, returns zero and sets `errno' to EDOM.</p>
 <h2>SEE ALSO</h2>
<p>, <b>exlights</b>(3alleg4), <b>exspline</b>(3alleg4)</p>
