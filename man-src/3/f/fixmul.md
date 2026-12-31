---

title: "fixmul(3)"
name: "fixmul"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixmul/"
description: "fixmul – Multiplies two fixed point values together. Allegro game programming library."
---

<p>fixmul – Multiplies two fixed point values together. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixmul(fixed x, fixed y);</code></pre><h2>DESCRIPTION</h2>
<p>A fixed point value can be multiplied or divided by an integer with the normal `*' and `/' operators. To multiply two fixed point values, though, you must use this function.</p>
<p>If an overflow occurs, `errno' will be set and the maximum possible value will be returned, but `errno' is not cleared if the operation is successful. This means that if you are going to test for overflow you should set `errno=0' before calling fixmul(). Example:</p>

<pre>   fixed result;
   
   /* This will put 30000 into `result'. */
   result = fixmul(itofix(10), itofix(3000));
   /* But this overflows, and sets `errno'. */
   result = fixmul(itofix(100), itofix(3000));
   ASSERT(!errno);</pre> <h2>RETURN VALUE</h2>
<p>Returns the clamped result of multiplying `x' by `y', setting `errno' to ERANGE if there was an overflow.</p>
 <h2>SEE ALSO</h2>
<p><b>fixadd</b>(3alleg4), <b>fixsub</b>(3alleg4), <b>fixdiv</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exfixed</b>(3alleg4), <b>exspline</b>(3alleg4), <b>exstars</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
