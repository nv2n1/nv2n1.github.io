---

title: "initstate_r(3)"
name: "initstate_r"
section: "3"
letter: "i"
url: "/docs/linux/man/3-initstate_r/"
description: "random_r, srandom_r, initstate_r, setstate_r – reentrant random number generator"
---

<p>random_r, srandom_r, initstate_r, setstate_r – reentrant random number generator</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int random_r(struct random_data *restrict buf,
             int32_t *restrict result);
int srandom_r(unsigned int seed, struct random_data *buf);
int initstate_r(unsigned int seed,
             char statebuf[restrict .statelen], size_t statelen,
             struct random_data *restrict buf);
int setstate_r(char *restrict statebuf,
             struct random_data *restrict buf);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>random_r(), srandom_r(), initstate_r(), setstate_r():</p><pre><code>    /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are the reentrant equivalents of the functions described in <b><a href="/docs/linux/man/3-random/">random</a></b>(3). They are suitable for use in multithreaded programs where each thread needs to obtain an independent, reproducible sequence of random numbers.</p>
<p>The <b>random_r</b>() function is like <b><a href="/docs/linux/man/3-random/">random</a></b>(3), except that instead of using state information maintained in a global variable, it uses the state information in the argument pointed to by <i>buf</i>, which must have been previously initialized by <b>initstate_r</b>(). The generated random number is returned in the argument <i>result</i>.</p>
<p>The <b>srandom_r</b>() function is like <b><a href="/docs/linux/man/3-srandom/">srandom</a></b>(3), except that it initializes the seed for the random number generator whose state is maintained in the object pointed to by <i>buf</i>, which must have been previously initialized by <b>initstate_r</b>(), instead of the seed associated with the global state variable.</p>
<p>The <b>initstate_r</b>() function is like <b><a href="/docs/linux/man/3-initstate/">initstate</a></b>(3), except that it initializes the state in the object pointed to by <i>buf</i>, rather than initializing the global state variable. Before calling this function, the <i>buf.state</i> field must be initialized to NULL. The <b>initstate_r</b>() function records a pointer to the <i>statebuf</i> argument inside the structure pointed to by <i>buf</i>. Thus, <i>statebuf</i> should not be deallocated so long as <i>buf</i> is still in use. (So, <i>statebuf</i> should typically be allocated as a static variable, or allocated on the heap using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) or similar.)</p>
<p>The <b>setstate_r</b>() function is like <b><a href="/docs/linux/man/3-setstate/">setstate</a></b>(3), except that it modifies the state in the object pointed to by <i>buf</i>, rather than modifying the global state variable. <i>state</i> must first have been initialized using <b>initstate_r</b>() or be the result of a previous call of <b>setstate_r</b>().</p> <h2>RETURN VALUE</h2>
<p>All of these functions return 0 on success. On error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>A state array of less than 8 bytes was specified to <b>initstate_r</b>().</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>statebuf</i> or <i>buf</i> argument to <b>setstate_r</b>() was NULL.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>buf</i> or <i>result</i> argument to <b>random_r</b>() was NULL.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>random_r (), srandom_r (), initstate_r (), setstate_r ()</td> <td>Thread safety</td> <td>MT-Safe race:buf</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>BUGS</h2>
<p>The <b>initstate_r</b>() interface is confusing. It appears that the <i>random_data</i> type is intended to be opaque, but the implementation requires the user to either initialize the <i>buf.state</i> field to NULL or zero out the entire structure before the call.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-drand48/">drand48</a></b>(3), <b><a href="/docs/linux/man/3-rand/">rand</a></b>(3), <b><a href="/docs/linux/man/3-random/">random</a></b>(3)</p>
