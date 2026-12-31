---

title: "fixtof(3)"
name: "fixtof"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixtof/"
description: "fixtof – Converts a fixed point to floating point. Allegro game programming library."
---

<p>fixtof – Converts a fixed point to floating point. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
double fixtof(fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>Converts fixed point to floating point. Example:</p>

<pre>   float result;
   
   /* This will put 33.33333 into `result'. */
   result = fixtof(itofix(100) / 3);
   /* This will put 16.66666 into `result'. */
   result = fixtof(itofix(100) / 6);</pre>
 <h2>SEE ALSO</h2>
<p><b>ftofix</b>(3alleg4), <b>itofix</b>(3alleg4), <b>fixtoi</b>(3alleg4), <b>exfixed</b>(3alleg4), <b>exspline</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
