---

title: "fixsin(3)"
name: "fixsin"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixsin/"
description: "fixsin – Fixed point sine of binary angles. Allegro game programming library."
---

<p>fixsin – Fixed point sine of binary angles. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixsin(fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>This function finds the sine of a value using a lookup table. The input value must be a fixed point binary angle. Example:</p>

<pre>   fixed angle;
   int result;
   
   /* Set the binary angle to 90 degrees. */
   angle = itofix(64);
   /* The sine of 90 degrees is one. */
   result = fixtoi(fixsin(angle));
   ASSERT(result == 1);</pre> <h2>RETURN VALUE</h2>
<p>Returns the sine of a fixed point binary format angle. The return value will be in radians.</p>
 <h2>SEE ALSO</h2>
<p>, <b>ex12bit</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>exblend</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exspline</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
