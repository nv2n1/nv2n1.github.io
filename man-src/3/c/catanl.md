---

title: "catanl(3)"
name: "catanl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catanl/"
description: "catan, catanf, catanl – complex arc tangents"
---

<p>catan, catanf, catanl – complex arc tangents</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex catan(double complex z);
float complex catanf(float complex z);
long double complex catanl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex arc tangent of <i>z</i>. If <i>y = catan(z)</i>, then <i>z = ctan(y)</i>. The real part of <i>y</i> is chosen in the interval [-pi/2, pi/2].</p>
<p>One has:</p>

<pre>catan(z) = (clog(1 + i * z) - clog(1 - i * z)) / (2 * i)
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>catan (), catanf (), catanl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. C99, POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<pre>/* Link with &quot;-lm&quot; */
#include &lt;complex.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    double complex z, c, f;
    double complex i = I;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;real&gt; &lt;imag&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    z = atof(argv[1]) + atof(argv[2]) * I;
    c = catan(z);
    printf(&quot;catan() = %6.3f %6.3f*i\n&quot;, creal(c), cimag(c));
    f = (clog(1 + i * z) - clog(1 - i * z)) / (2 * i);
    printf(&quot;formula = %6.3f %6.3f*i\n&quot;, creal(f), cimag(f));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ccos/">ccos</a></b>(3), <b><a href="/docs/linux/man/3-clog/">clog</a></b>(3), <b><a href="/docs/linux/man/3-ctan/">ctan</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
