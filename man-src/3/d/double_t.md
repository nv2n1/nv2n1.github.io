---

title: "double_t(3)"
name: "double_t"
section: "3"
letter: "d"
url: "/docs/linux/man/3-double_t/"
description: "float_t, double_t – most efficient floating types"
---

<p>float_t, double_t – most efficient floating types</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
typedef /* ... */ float_t;
typedef /* ... */ double_t;</code></pre><h2>DESCRIPTION</h2>
<p>The implementation's most efficient floating types at least as wide as <i>float</i> and <i>double</i> respectively. Their type depends on the value of the macro <b>FLT_EVAL_METHOD</b> (defined in <i>&lt;float.h&gt;</i>):</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>FLT_EVAL_METHOD</b></td> <td style="text-align: right;"><i>float_t</i></td> <td style="text-align: right;"><i>double_t</i></td> </tr> <tr> <td style="text-align: right;">0</td> <td style="text-align: right;"><i>float</i></td> <td style="text-align: right;"><i>double</i></td> </tr> <tr> <td style="text-align: right;">1</td> <td style="text-align: right;"><i>double</i></td> <td style="text-align: right;"><i>double</i></td> </tr> <tr> <td style="text-align: right;">2</td> <td style="text-align: right;"><i>long double</i></td> <td style="text-align: right;"><i>long double</i></td> </tr>
</table>
<p>For other values of <b>FLT_EVAL_METHOD</b>, the types of <i>float_t</i> and <i>double_t</i> are implementation-defined.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b>float.h</b>(0p), <b>math.h</b>(0p)</p>
