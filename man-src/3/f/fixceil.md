---

title: "fixceil(3)"
name: "fixceil"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixceil/"
description: "fixceil – Returns the smallest integer not less than x. Allegro game programming library."
---

<p>fixceil – Returns the smallest integer not less than x. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int fixceil(fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the smallest integer not less than x. That is, it rounds towards positive infinity. Example:</p>

<pre>   int result;
   /* This will put 34 into `result'. */
   result = fixceil(itofix(100) / 3);
   /* This will round up to 17. */
   result = fixceil(itofix(100) / 6);</pre>
 <h2>SEE ALSO</h2>
<p><b>fixtoi</b>(3alleg4), <b>fixfloor</b>(3alleg4)</p>
