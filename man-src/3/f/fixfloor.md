---

title: "fixfloor(3)"
name: "fixfloor"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixfloor/"
description: "fixfloor – Returns the greatest integer not greater than x. Allegro game programming library."
---

<p>fixfloor – Returns the greatest integer not greater than x. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int fixfloor(fixed x);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the greatest integer not greater than x. That is, it rounds towards negative infinity. Example:</p>

<pre>   int result;
   /* This will put 33 into `result'. */
   result = fixfloor(itofix(100) / 3);
   /* And this will round down to 16. */
   result = fixfloor(itofix(100) / 6);</pre>
 <h2>SEE ALSO</h2>
<p><b>fixtoi</b>(3alleg4), <b>fixceil</b>(3alleg4)</p>
