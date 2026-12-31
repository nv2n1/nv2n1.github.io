---

title: "fixdiv(3)"
name: "fixdiv"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixdiv/"
description: "fixdiv – Fixed point division. Allegro game programming library."
---

<p>fixdiv – Fixed point division. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixdiv(fixed x, fixed y);</code></pre><h2>DESCRIPTION</h2>
<p>A fixed point value can be divided by an integer with the normal `/' operator. To divide two fixed point values, though, you must use this function. If a division by zero occurs, `errno' will be set and the maximum possible value will be returned, but `errno' is not cleared if the operation is successful. This means that if you are going to test for division by zero you should set `errno=0' before calling fixdiv(). Example:</p>

<pre>   fixed result;
   /* This will put 0.06060 `result'. */
   result = fixdiv(itofix(2), itofix(33));
   /* This will put 0 into `result'. */
   result = fixdiv(0, itofix(-30));
   /* Sets `errno' and puts -32768 into `result'. */
   result = fixdiv(itofix(-100), itofix(0));
   ASSERT(!errno); /* This will fail. */</pre> <h2>RETURN VALUE</h2>
<p>Returns the result of dividing `x' by `y'. If `y' is zero, returns the maximum possible fixed point value and sets `errno' to ERANGE.</p>
 <h2>SEE ALSO</h2>
<p><b>fixadd</b>(3alleg4), <b>fixsub</b>(3alleg4), <b>fixmul</b>(3alleg4), <b>exfixed</b>(3alleg4)</p>
