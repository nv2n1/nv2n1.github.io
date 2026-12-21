---
title: "rand_r(3)"
name: "rand_r"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_r/"
description: "rand, rand_r, srand – pseudo-random number generator"
---

<p>rand, rand_r, srand – pseudo-random number generator</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int rand(void);
void srand(unsigned int seed);
[[deprecated]] int rand_r(unsigned int *seedp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>rand_r():</p><pre><code>    Since glibc 2.24:
        _POSIX_C_SOURCE &gt;= 199506L
    glibc 2.23 and earlier
        _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rand</b>() function returns a pseudo-random integer in the range 0 to <b>RAND_MAX</b> inclusive (i.e., the mathematical range [<b>0</b>, <b>RAND_MAX</b>]).</p>
<p>The <b>srand</b>() function sets its argument as the seed for a new sequence of pseudo-random integers to be returned by <b>rand</b>(). These sequences are repeatable by calling <b>srand</b>() with the same seed value.</p>
<p>If no seed value is provided, the <b>rand</b>() function is automatically seeded with a value of 1.</p>
<p>The function <b>rand</b>() is not reentrant, since it uses hidden state that is modified on each call. This might just be the seed value to be used by the next call, or it might be something more elaborate. In order to get reproducible behavior in a threaded application, this state must be made explicit; this can be done using the reentrant function <b>rand_r</b>().</p>
<p>Like <b>rand</b>(), <b>rand_r</b>() returns a pseudo-random integer in the range [<b>0</b>, <b>RAND_MAX</b>]. The <i>seedp</i> argument is a pointer to an <i>unsigned int</i> that is used to store state between calls. If <b>rand_r</b>() is called with the same initial value for the integer pointed to by <i>seedp</i>, and that value is not modified between calls, then the same pseudo-random sequence will result.</p>
<p>The value pointed to by the <i>seedp</i> argument of <b>rand_r</b>() provides only a very small amount of state, so this function will be a weak pseudo-random generator. Try <b><a href="/docs/linux/man/3-drand48_r/">drand48_r</a></b>(3) instead.</p> <h2>RETURN VALUE</h2>
<p>The <b>rand</b>() and <b>rand_r</b>() functions return a value between 0 and <b>RAND_MAX</b> (inclusive). The <b>srand</b>() function returns no value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>rand (), rand_r (), srand ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The versions of <b>rand</b>() and <b>srand</b>() in the Linux C Library use the same random number generator as <b><a href="/docs/linux/man/3-random/">random</a></b>(3) and <b><a href="/docs/linux/man/3-srandom/">srandom</a></b>(3), so the lower-order bits should be as random as the higher-order bits. However, on older <b>rand</b>() implementations, and on current implementations on different systems, the lower-order bits are much less random than the higher-order bits. Do not use this function in applications intended to be portable when good randomness is needed. (Use <b><a href="/docs/linux/man/3-random/">random</a></b>(3) instead.)</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>rand</b>()</dt> 
 
<dt><b>srand</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>rand_r</b>()</dt> 
<dd>POSIX.1-2008.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>rand</b>()</dt> 
 
<dt><b>srand</b>()</dt> 
<dd>SVr4, 4.3BSD, C89, POSIX.1-2001.</dd> 
<dt><b>rand_r</b>()</dt> 
<dd>POSIX.1-2001. Obsolete in POSIX.1-2008.</dd>
</dl> <h2>EXAMPLES</h2>
<p>POSIX.1-2001 gives the following example of an implementation of <b>rand</b>() and <b>srand</b>(), possibly useful when one needs the same sequence on two different machines.</p>

<pre>static unsigned long next = 1;
/* RAND_MAX assumed to be 32767 */
int myrand(void) {
    next = next * 1103515245 + 12345;
    return((unsigned) (next/65536) % 32768);
}
void mysrand(unsigned int seed) {
    next = seed;
}
</pre><p>The following program can be used to display the pseudo-random sequence produced by <b>rand</b>() when given a particular seed. When the seed is <i>-1</i>, the program uses a random seed.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    int           r;
    unsigned int  seed, nloops;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;seed&gt; &lt;nloops&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    seed = atoi(argv[1]);
    nloops = atoi(argv[2]);
    if (seed == -1) {
        seed = arc4random();
        printf(&quot;seed: %u\n&quot;, seed);
    }
    srand(seed);
    for (unsigned int j = 0; j &lt; nloops; j++) {
        r =  rand();
        printf(&quot;%d\n&quot;, r);
    }
    exit(EXIT_SUCCESS);
}
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-drand48/">drand48</a></b>(3), <b><a href="/docs/linux/man/3-random/">random</a></b>(3)</p>
