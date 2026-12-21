---

title: "catanhf(3)"
name: "catanhf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catanhf/"
description: "catanh, catanhf, catanhl – complex arc tangents hyperbolic"
---

<p>catanh, catanhf, catanhl – complex arc tangents hyperbolic</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex catanh(double complex z);
float complex catanhf(float complex z);
long double complex catanhl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex arc hyperbolic tangent of <i>z</i>. If <i>y = catanh(z)</i>, then <i>z = ctanh(y)</i>. The imaginary part of <i>y</i> is chosen in the interval [-pi/2,pi/2].</p>
<p>One has:</p>

<pre>catanh(z) = 0.5 * (clog(1 + z) - clog(1 - z))
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>catanh (), catanhf (), catanhl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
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
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;real&gt; &lt;imag&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    z = atof(argv[1]) + atof(argv[2]) * I;
    c = catanh(z);
    printf(&quot;catanh() = %6.3f %6.3f*i\n&quot;, creal(c), cimag(c));
    f = 0.5 * (clog(1 + z) - clog(1 - z));
    printf(&quot;formula  = %6.3f %6.3f*i\n&quot;, creal(f), cimag(f));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-atanh/">atanh</a></b>(3), <b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cimag/">cimag</a></b>(3), <b><a href="/docs/linux/man/3-ctanh/">ctanh</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
