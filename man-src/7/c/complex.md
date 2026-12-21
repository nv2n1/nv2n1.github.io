---
title: "complex(7)"
name: "complex"
section: "7"
letter: "c"
url: "/docs/linux/man/7-complex/"
description: "complex – basics of complex mathematics"
---

<p>complex – basics of complex mathematics</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;complex.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Complex numbers are numbers of the form z = a+b*i, where a and b are real numbers and i = sqrt(-1), so that i*i = -1.</p>
<p>There are other ways to represent that number. The pair (a,b) of real numbers may be viewed as a point in the plane, given by X- and Y-coordinates. This same point may also be described by giving the pair of real numbers (r,phi), where r is the distance to the origin O, and phi the angle between the X-axis and the line Oz. Now z = r*exp(i*phi) = r*(cos(phi)+i*sin(phi)).</p>
<p>The basic operations are defined on z = a+b*i and w = c+d*i as:</p>
<dl> 
<dt><b>addition: z+w = (a+c) + (b+d)*i</b></dt> 
 
<dt><b>multiplication: z*w = (a*c - b*d) + (a*d + b*c)*i</b></dt> 
 
<dt><b>division: z/w = ((a*c + b*d)/(c*c + d*d)) + ((b*c - a*d)/(c*c + d*d))*i</b></dt> 

</dl>
<p>Nearly all math function have a complex counterpart but there are some complex-only functions.</p> <h2>EXAMPLES</h2>
<p>Your C-compiler can work with complex numbers if it supports the C99 standard. The imaginary unit is represented by I.</p>

<pre>/* check that exp(i * pi) == -1 */
#include &lt;math.h&gt;        /* for atan */
#include &lt;stdio.h&gt;
#include &lt;complex.h&gt;
int
main(void)
{
    double pi = 4 * atan(1.0);
    double complex z = cexp(I * pi);
    printf(&quot;%f + %f * i\n&quot;, creal(z), cimag(z));
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cabs/">cabs</a></b>(3), <b><a href="/docs/linux/man/3-cacos/">cacos</a></b>(3), <b><a href="/docs/linux/man/3-cacosh/">cacosh</a></b>(3), <b><a href="/docs/linux/man/3-carg/">carg</a></b>(3), <b><a href="/docs/linux/man/3-casin/">casin</a></b>(3), <b><a href="/docs/linux/man/3-casinh/">casinh</a></b>(3), <b><a href="/docs/linux/man/3-catan/">catan</a></b>(3), <b><a href="/docs/linux/man/3-catanh/">catanh</a></b>(3), <b><a href="/docs/linux/man/3-ccos/">ccos</a></b>(3), <b><a href="/docs/linux/man/3-ccosh/">ccosh</a></b>(3), <b><a href="/docs/linux/man/3-cerf/">cerf</a></b>(3), <b><a href="/docs/linux/man/3-cexp/">cexp</a></b>(3), <b><a href="/docs/linux/man/3-cexp2/">cexp2</a></b>(3), <b><a href="/docs/linux/man/3-cimag/">cimag</a></b>(3), <b><a href="/docs/linux/man/3-clog/">clog</a></b>(3), <b><a href="/docs/linux/man/3-clog10/">clog10</a></b>(3), <b><a href="/docs/linux/man/3-clog2/">clog2</a></b>(3), <b>conj</b>(3), <b><a href="/docs/linux/man/3-cpow/">cpow</a></b>(3), <b><a href="/docs/linux/man/3-cproj/">cproj</a></b>(3), <b><a href="/docs/linux/man/3-creal/">creal</a></b>(3), <b><a href="/docs/linux/man/3-csin/">csin</a></b>(3), <b><a href="/docs/linux/man/3-csinh/">csinh</a></b>(3), <b><a href="/docs/linux/man/3-csqrt/">csqrt</a></b>(3), <b><a href="/docs/linux/man/3-ctan/">ctan</a></b>(3), <b><a href="/docs/linux/man/3-ctanh/">ctanh</a></b>(3)</p>
