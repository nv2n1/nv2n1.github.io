---

title: "itofix(3)"
name: "itofix"
section: "3"
letter: "i"
url: "/docs/linux/man/3-itofix/"
description: "itofix – Converts an integer to fixed point. Allegro game programming library."
---

<p>itofix – Converts an integer to fixed point. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed itofix(int x);</code></pre><h2>DESCRIPTION</h2>
<p>Converts an integer to fixed point. This is the same thing as x&lt;&lt;16. Remember that overflows (trying to convert an integer greater than 32767) and underflows (trying to convert an integer lesser than -32768) are not detected even in debug builds! The values simply &quot;wrap around&quot;. Example:</p>

<pre>   fixed number;
   /* This conversion is OK. */
   number = itofix(100);
   ASSERT(fixtoi(number) == 100);
   number = itofix(64000);
   /* This check will fail in debug builds. */
   ASSERT(fixtoi(number) == 64000);</pre> <h2>RETURN VALUE</h2>
<p>Returns the value of the integer converted to fixed point ignoring overflows.</p>
 <h2>SEE ALSO</h2>
<p><b>fixtoi</b>(3alleg4), <b>ftofix</b>(3alleg4), <b>fixtof</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exblend</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exfixed</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exspline</b>(3alleg4), <b>exsprite</b>(3alleg4), <b>exstars</b>(3alleg4)</p>
