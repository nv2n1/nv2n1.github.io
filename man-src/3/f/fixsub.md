---

title: "fixsub(3)"
name: "fixsub"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fixsub/"
description: "fixsub – Safe function to subtract fixed point numbers clamping underflow. Allegro game programming library."
---

<p>fixsub – Safe function to subtract fixed point numbers clamping underflow. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
fixed fixsub(fixed x, fixed y);</code></pre><h2>DESCRIPTION</h2>
<p>Although fixed point numbers can be subtracted with the normal '-' integer operator, that doesn't provide any protection against overflow. If overflow is a problem, you should use this function instead. It is slower than using integer operators, but if an overflow occurs it will set `errno' and clamp the result, rather than just letting it wrap. Example:</p>

<pre>   fixed result;
   /* This will put 4965 into `result'. */
   result = fixsub(itofix(5000), itofix(35));
   /* Sets `errno' and puts -32768 into `result'. */
   result = fixsub(itofix(-31000), itofix(3000));
   ASSERT(!errno); /* This will fail. */</pre> <h2>RETURN VALUE</h2>
<p>Returns the clamped result of subtracting `y' from `x', setting `errno' to ERANGE if there was an overflow.</p>
 <h2>SEE ALSO</h2>
<p><b>fixadd</b>(3alleg4), <b>fixmul</b>(3alleg4), <b>fixdiv</b>(3alleg4)</p>
