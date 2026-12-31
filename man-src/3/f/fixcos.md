---

title: "fixcos(3)"
name: "fixcos"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixcos/"
description: "fixcos – Fixed point cosine of binary angles. Allegro game programming library."
---

<p>fixcos – Fixed point cosine of binary angles. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixcos(fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>This function finds the cosine of a value using a lookup table. The input value must be a fixed point binary angle. Example:</p>

<pre>   fixed angle;
   float result;
   
   /* Set the binary angle to 45 degrees. */
   angle = itofix(32);
   /* The cosine of 45 degrees is about 0.7071. */
   result = fixtof(fixcos(angle));
   ASSERT(result &gt; 0.7 &amp;&amp; result &lt; 0.71);</pre> <h2>RETURN VALUE</h2>
<p>Returns the cosine of a fixed point binary format angle. The return value will be in radians.</p>
 <h2>SEE ALSO</h2>
<p>, <b>ex12bit</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>exblend</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exspline</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
