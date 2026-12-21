---

title: "initstate(3)"
name: "initstate"
section: "3"
letter: "i"
url: "/docs/linux/man/3-initstate/"
description: "random, srandom, initstate, setstate – random number generator"
---

<p>random, srandom, initstate, setstate – random number generator</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
long random(void);
void srandom(unsigned int seed);
char *initstate(size_t n;
                unsigned int seed, char state[n], size_t n);
char *setstate(char *state);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>random(), srandom(), initstate(), setstate():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>random</b>() function uses a nonlinear additive feedback random number generator employing a default table of size 31 long integers to return successive pseudo-random numbers in the range from 0 to 2^31 - 1. The period of this random number generator is very large, approximately <i>16 * ((2^31) - 1)</i>.</p>
<p>The <b>srandom</b>() function sets its argument as the seed for a new sequence of pseudo-random integers to be returned by <b>random</b>(). These sequences are repeatable by calling <b>srandom</b>() with the same seed value. If no seed value is provided, the <b>random</b>() function is automatically seeded with a value of 1.</p>
<p>The <b>initstate</b>() function allows a state array <i>state</i> to be initialized for use by <b>random</b>(). The size of the state array <i>n</i> is used by <b>initstate</b>() to decide how sophisticated a random number generator it should use—the larger the state array, the better the random numbers will be. Current &quot;optimal&quot; values for the size of the state array <i>n</i> are 8, 32, 64, 128, and 256 bytes; other amounts will be rounded down to the nearest known amount. Using less than 8 bytes results in an error. <i>seed</i> is the seed for the initialization, which specifies a starting point for the random number sequence, and provides for restarting at the same point.</p>
<p>The <b>setstate</b>() function changes the state array used by the <b>random</b>() function. The state array <i>state</i> is used for random number generation until the next call to <b>initstate</b>() or <b>setstate</b>(). <i>state</i> must first have been initialized using <b>initstate</b>() or be the result of a previous call of <b>setstate</b>().</p> <h2>RETURN VALUE</h2>
<p>The <b>random</b>() function returns a value between 0 and <i>(2^31) - 1</i>. The <b>srandom</b>() function returns no value.</p>
<p>The <b>initstate</b>() function returns a pointer to the previous state array. On failure, it returns NULL, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>setstate</b>() returns a pointer to the previous state array. On failure, it returns NULL, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>state</i> argument given to <b>setstate</b>() was NULL.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A state array of less than 8 bytes was specified to <b>initstate</b>().</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>random (), srandom (), initstate (), setstate ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.3BSD.</p> <h2>NOTES</h2>
<p>Random-number generation is a complex topic. <i>Numerical Recipes in C: The Art of Scientific Computing</i> (William H. Press, Brian P. Flannery, Saul A. Teukolsky, William T. Vetterling; New York: Cambridge University Press, 2007, 3rd ed.) provides an excellent discussion of practical random-number generation issues in Chapter 7 (Random Numbers).</p>
<p>For a more theoretical discussion which also covers many practical issues in depth, see Chapter 3 (Random Numbers) in Donald E. Knuth's <i>The Art of Computer Programming</i>, volume 2 (Seminumerical Algorithms), 2nd ed.; Reading, Massachusetts: Addison-Wesley Publishing Company, 1981.</p> <h2>CAVEATS</h2>
<p>The <b>random</b>() function should not be used in multithreaded programs where reproducible behavior is required. Use <b><a href="/docs/linux/man/3-random_r/">random_r</a></b>(3) for that purpose.</p> <h2>BUGS</h2>
<p>According to POSIX, <b>initstate</b>() should return NULL on error. In the glibc implementation, <i>errno</i> is (as specified) set on error, but the function does not return NULL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getrandom/">getrandom</a></b>(2), <b><a href="/docs/linux/man/3-drand48/">drand48</a></b>(3), <b><a href="/docs/linux/man/3-rand/">rand</a></b>(3), <b><a href="/docs/linux/man/3-random_r/">random_r</a></b>(3), <b><a href="/docs/linux/man/3-srand/">srand</a></b>(3)</p>
