---

title: "cacoshf(3)"
name: "cacoshf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cacoshf/"
description: "cacosh, cacoshf, cacoshl – complex arc hyperbolic cosine"
---

<p>cacosh, cacoshf, cacoshl – complex arc hyperbolic cosine</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex cacosh(double complex z);
float complex cacoshf(float complex z);
long double complex cacoshl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex arc hyperbolic cosine of <i>z</i>. If <i>y = cacosh(z)</i>, then <i>z = ccosh(y)</i>. The imaginary part of <i>y</i> is chosen in the interval [-pi,pi]. The real part of <i>y</i> is chosen nonnegative.</p>
<p>One has:</p>

<pre>    cacosh(z) = 2 * clog(csqrt((z + 1) / 2) + csqrt((z - 1) / 2))</pre> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cacosh (), cacoshf (), cacoshl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001. glibc 2.1.</p> <h2>EXAMPLES</h2>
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
    c = cacosh(z);
    printf(&quot;cacosh() = %6.3f %6.3f*i\n&quot;, creal(c), cimag(c));
    f = 2 * clog(csqrt((z + 1)/2) + csqrt((z - 1)/2));
    printf(&quot;formula  = %6.3f %6.3f*i\n&quot;, creal(f), cimag(f));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-acosh/">acosh</a></b>(3), <b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-ccosh/">ccosh</a></b>(3), <b><a href="/docs/linux/man/3-cimag/">cimag</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
