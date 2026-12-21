---

title: "clock(3)"
name: "clock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clock/"
description: "clock – determine processor time"
---

<p>clock – determine processor time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
clock_t clock(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>clock</b>() function returns an approximation of processor time used by the program.</p> <h2>RETURN VALUE</h2>
<p>The value returned is the CPU time used so far as a <i>clock_t</i>; to get the number of seconds used, divide by <b>CLOCKS_PER_SEC</b>. If the processor time used is not available or its value cannot be represented, the function returns the value <i>(clock_t) -1</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>clock ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>XSI requires that <b>CLOCKS_PER_SEC</b> equals 1000000 independent of the actual resolution.</p>
<p>On several other implementations, the value returned by <b>clock</b>() also includes the times of any children whose status has been collected via <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) (or another wait-type call). Linux does not include the times of waited-for children in the value returned by <b>clock</b>(). The <b><a href="/docs/linux/man/2-times/">times</a></b>(2) function, which explicitly returns (separate) information about the caller and its children, may be preferable.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p>
<p>In glibc 2.17 and earlier, <b>clock</b>() was implemented on top of <b><a href="/docs/linux/man/2-times/">times</a></b>(2). For improved accuracy, since glibc 2.18, it is implemented on top of <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) (using the <b>CLOCK_PROCESS_CPUTIME_ID</b> clock).</p> <h2>NOTES</h2>
<p>The C standard allows for arbitrary values at the start of the program; subtract the value returned from a call to <b>clock</b>() at the start of the program to get maximum portability.</p>
<p>Note that the time can wrap around. On a 32-bit system where <b>CLOCKS_PER_SEC</b> equals 1000000 this function will return the same value approximately every 72 minutes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2), <b><a href="/docs/linux/man/2-times/">times</a></b>(2)</p>
