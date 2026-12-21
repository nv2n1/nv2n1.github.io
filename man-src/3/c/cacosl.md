---

title: "cacosl(3)"
name: "cacosl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cacosl/"
description: "cacos, cacosf, cacosl – complex arc cosine"
---

<p>cacos, cacosf, cacosl – complex arc cosine</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;
double complex cacos(double complex z);
float complex cacosf(float complex z);
long double complex cacosl(long double complex z);</code></pre><h2>DESCRIPTION</h2>
<p>These functions calculate the complex arc cosine of <i>z</i>. If <i>y = cacos(z)</i>, then <i>z = ccos(y)</i>. The real part of <i>y</i> is chosen in the interval [0,pi].</p>
<p>One has:</p>

<pre>    cacos(z) = -i * clog(z + i * csqrt(1 - z * z))</pre> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>cacos (), cacosf (), cacosl ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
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
    c = cacos(z);
    printf(&quot;cacos() = %6.3f %6.3f*i\n&quot;, creal(c), cimag(c));
    f = -i * clog(z + i * csqrt(1 - z * z));
    printf(&quot;formula = %6.3f %6.3f*i\n&quot;, creal(f), cimag(f));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ccos/">ccos</a></b>(3), <b><a href="/docs/linux/man/3-clog/">clog</a></b>(3), <b><a href="/docs/linux/man/7-complex/">complex</a></b>(7)</p>
