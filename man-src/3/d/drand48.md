---

title: "drand48(3)"
name: "drand48"
section: "3"
letter: "d"
url: "/docs/linux/man/3-drand48/"
description: "drand48, erand48, lrand48, nrand48, mrand48, jrand48, srand48, seed48, lcong48 – generate uniformly distributed pseudo-random numbers"
---

<p>drand48, erand48, lrand48, nrand48, mrand48, jrand48, srand48, seed48, lcong48 – generate uniformly distributed pseudo-random numbers</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
double drand48(void);
double erand48(unsigned short xsubi[3]);
long lrand48(void);
long nrand48(unsigned short xsubi[3]);
long mrand48(void);
long jrand48(unsigned short xsubi[3]);
void srand48(long seedval);
unsigned short *seed48(unsigned short seed16v[3]);
void lcong48(unsigned short param[7]);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>All functions shown above:</p><pre><code>    _XOPEN_SOURCE
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions generate pseudo-random numbers using the linear congruential algorithm and 48-bit integer arithmetic.</p>
<p>The <b>drand48</b>() and <b>erand48</b>() functions return nonnegative double-precision floating-point values uniformly distributed over the interval [0.0, 1.0).</p>
<p>The <b>lrand48</b>() and <b>nrand48</b>() functions return nonnegative long integers uniformly distributed over the interval [0, 2^31).</p>
<p>The <b>mrand48</b>() and <b>jrand48</b>() functions return signed long integers uniformly distributed over the interval [-2^31, 2^31).</p>
<p>The <b>srand48</b>(), <b>seed48</b>(), and <b>lcong48</b>() functions are initialization functions, one of which should be called before using <b>drand48</b>(), <b>lrand48</b>(), or <b>mrand48</b>(). The functions <b>erand48</b>(), <b>nrand48</b>(), and <b>jrand48</b>() do not require an initialization function to be called first.</p>
<p>All the functions work by generating a sequence of 48-bit integers, <i>Xi</i>, according to the linear congruential formula:</p>

<pre><b>Xn+1 = (aXn + c) mod m, where n &gt;= 0</b>
</pre><p>The parameter <i>m</i> = 2^48, hence 48-bit integer arithmetic is performed. Unless <b>lcong48</b>() is called, <i>a</i> and <i>c</i> are given by:</p>

<pre><b>a = 0x5DEECE66D</b>
<b>c = 0xB</b>
</pre><p>The value returned by any of the functions <b>drand48</b>(), <b>erand48</b>(), <b>lrand48</b>(), <b>nrand48</b>(), <b>mrand48</b>(), or <b>jrand48</b>() is computed by first generating the next 48-bit <i>Xi</i> in the sequence. Then the appropriate number of bits, according to the type of data item to be returned, is copied from the high-order bits of <i>Xi</i> and transformed into the returned value.</p>
<p>The functions <b>drand48</b>(), <b>lrand48</b>(), and <b>mrand48</b>() store the last 48-bit <i>Xi</i> generated in an internal buffer. The functions <b>erand48</b>(), <b>nrand48</b>(), and <b>jrand48</b>() require the calling program to provide storage for the successive <i>Xi</i> values in the array argument <i>xsubi</i>. The functions are initialized by placing the initial value of <i>Xi</i> into the array before calling the function for the first time.</p>
<p>The initializer function <b>srand48</b>() sets the high order 32-bits of <i>Xi</i> to the argument <i>seedval</i>. The low order 16-bits are set to the arbitrary value 0x330E.</p>
<p>The initializer function <b>seed48</b>() sets the value of <i>Xi</i> to the 48-bit value specified in the array argument <i>seed16v</i>. The previous value of <i>Xi</i> is copied into an internal buffer and a pointer to this buffer is returned by <b>seed48</b>().</p>
<p>The initialization function <b>lcong48</b>() allows the user to specify initial values for <i>Xi</i>, <i>a</i>, and <i>c</i>. Array argument elements <i>param[0-2]</i> specify <i>Xi</i>, <i>param[3-5]</i> specify <i>a</i>, and <i>param[6]</i> specifies <i>c</i>. After <b>lcong48</b>() has been called, a subsequent call to either <b>srand48</b>() or <b>seed48</b>() will restore the standard values of <i>a</i> and <i>c</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>drand48 (), erand48 (), lrand48 (), nrand48 (), mrand48 (), jrand48 (), srand48 (), seed48 (), lcong48 ()</td> <td>Thread safety</td> <td>MT-Unsafe race:drand48</td> </tr>
</table>
<p>The above functions record global state information for the random number generator, so they are not thread-safe.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rand/">rand</a></b>(3), <b><a href="/docs/linux/man/3-random/">random</a></b>(3)</p>
