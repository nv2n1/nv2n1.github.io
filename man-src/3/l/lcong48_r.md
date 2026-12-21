---

title: "lcong48_r(3)"
name: "lcong48_r"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lcong48_r/"
description: "drand48_r, erand48_r, lrand48_r, nrand48_r, mrand48_r, jrand48_r, srand48_r, seed48_r, lcong48_r – generate uniformly distributed pseudo-random numbers reentrantly"
---

<p>drand48_r, erand48_r, lrand48_r, nrand48_r, mrand48_r, jrand48_r, srand48_r, seed48_r, lcong48_r – generate uniformly distributed pseudo-random numbers reentrantly</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int drand48_r(struct drand48_data *restrict buffer,
              double *restrict result);
int erand48_r(unsigned short xsubi[3],
              struct drand48_data *restrict buffer,
              double *restrict result);
int lrand48_r(struct drand48_data *restrict buffer,
              long *restrict result);
int nrand48_r(unsigned short xsubi[3],
              struct drand48_data *restrict buffer,
              long *restrict result);
int mrand48_r(struct drand48_data *restrict buffer,
              long *restrict result);
int jrand48_r(unsigned short xsubi[3],
              struct drand48_data *restrict buffer,
              long *restrict result);
int srand48_r(long int seedval, struct drand48_data *buffer);
int seed48_r(unsigned short seed16v[3], struct drand48_data *buffer);
int lcong48_r(unsigned short param[7], struct drand48_data *buffer);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>All functions shown above:</p><pre><code>    /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are the reentrant analogs of the functions described in <b><a href="/docs/linux/man/3-drand48/">drand48</a></b>(3). Instead of modifying the global random generator state, they use the supplied data <i>buffer</i>.</p>
<p>Before the first use, this struct must be initialized, for example, by filling it with zeros, or by calling one of the functions <b>srand48_r</b>(), <b>seed48_r</b>(), or <b>lcong48_r</b>().</p> <h2>RETURN VALUE</h2>
<p>The return value is 0.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>drand48_r (), erand48_r (), lrand48_r (), nrand48_r (), mrand48_r (), jrand48_r (), srand48_r (), seed48_r (), lcong48_r ()</td> <td>Thread safety</td> <td>MT-Safe race:buffer</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-drand48/">drand48</a></b>(3), <b><a href="/docs/linux/man/3-rand/">rand</a></b>(3), <b><a href="/docs/linux/man/3-random/">random</a></b>(3)</p>
