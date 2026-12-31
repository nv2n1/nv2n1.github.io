---

title: "fixtoi(3)"
name: "fixtoi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixtoi/"
description: "fixtoi – Converts a fixed point to integer with rounding. Allegro game programming library."
---

<p>fixtoi – Converts a fixed point to integer with rounding. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int fixtoi(fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>Converts fixed point to integer, rounding as required to the nearest integer. Example:</p>

<pre>   int result;
   /* This will put 33 into `result'. */
   result = fixtoi(itofix(100) / 3);
   /* But this will round up to 17. */
   result = fixtoi(itofix(100) / 6);</pre>
 <h2>SEE ALSO</h2>
<p><b>itofix</b>(3alleg4), <b>ftofix</b>(3alleg4), <b>fixtof</b>(3alleg4), <b>fixfloor</b>(3alleg4), <b>fixceil</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exblend</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exspline</b>(3alleg4), <b>exstars</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
