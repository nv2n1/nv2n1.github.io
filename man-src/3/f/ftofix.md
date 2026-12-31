---

title: "ftofix(3)"
name: "ftofix"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ftofix/"
description: "ftofix – Converts a floating point value to fixed point. Allegro game programming library."
---

<p>ftofix – Converts a floating point value to fixed point. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed ftofix(double x);</code></pre><h2>DESCRIPTION</h2>
<p>Converts a floating point value to fixed point. Unlike itofix(), this function clamps values which could overflow the type conversion, setting `errno' to ERANGE in the process if this happens. Example:</p>

<pre>   fixed number;
   number = itofix(-40000);
   ASSERT(fixfloor(number) == -32768);
   number = itofix(64000);
   ASSERT(fixfloor(number) == 32767);
   ASSERT(!errno); /* This will fail. */</pre> <h2>RETURN VALUE</h2>
<p>Returns the value of the floating point value converted to fixed point clamping overflows (and setting `errno').</p>
 <h2>SEE ALSO</h2>
<p><b>fixtof</b>(3alleg4), <b>itofix</b>(3alleg4), <b>fixtoi</b>(3alleg4), <b>exfixed</b>(3alleg4), <b>exrotscl</b>(3alleg4), <b>exspline</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
