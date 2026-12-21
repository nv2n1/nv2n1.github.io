---

title: "sbrk(2)"
name: "sbrk"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sbrk/"
description: "brk, sbrk – change data segment size"
---

<p>brk, sbrk – change data segment size</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int brk(void *addr);
void *sbrk(intptr_t increment);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>brk(), sbrk():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
            || ((_XOPEN_SOURCE &gt;= 500) &amp;&amp;
                ! (_POSIX_C_SOURCE &gt;= 200112L))
    From glibc 2.12 to glibc 2.19:
        _BSD_SOURCE || _SVID_SOURCE
            || ((_XOPEN_SOURCE &gt;= 500) &amp;&amp;
                ! (_POSIX_C_SOURCE &gt;= 200112L))
    Before glibc 2.12:
        _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE &gt;= 500</code></pre><h2>DESCRIPTION</h2>
<p><b>brk</b>() and <b>sbrk</b>() change the location of the <i>program break</i>, which defines the end of the process's data segment (i.e., the program break is the first location after the end of the uninitialized data segment). Increasing the program break has the effect of allocating memory to the process; decreasing the break deallocates memory.</p>
<p><b>brk</b>() sets the end of the data segment to the value specified by <i>addr</i>, when that value is reasonable, the system has enough memory, and the process does not exceed its maximum data size (see <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)).</p>
<p><b>sbrk</b>() increments the program's data space by <i>increment</i> bytes. Calling <b>sbrk</b>() with an <i>increment</i> of 0 can be used to find the current location of the program break.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>brk</b>() returns zero. On error, -1 is returned, and <i>errno</i> is set to <b>ENOMEM</b>.</p>
<p>On success, <b>sbrk</b>() returns the previous program break. (If the break was increased, then this value is a pointer to the start of the newly allocated memory). On error, <i>(void *) -1</i> is returned, and <i>errno</i> is set to <b>ENOMEM</b>.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD; SUSv1, marked LEGACY in SUSv2, removed in POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Avoid using <b>brk</b>() and <b>sbrk</b>(): the <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) memory allocation package is the portable and comfortable way of allocating memory.</p>
<p>Various systems use various types for the argument of <b>sbrk</b>(). Common are <i>int</i>, <i>ssize_t</i>, <i>ptrdiff_t</i>, <i>intptr_t</i>.</p> <h3>C library/kernel differences</h3>
<p>The return value described above for <b>brk</b>() is the behavior provided by the glibc wrapper function for the Linux <b>brk</b>() system call. (On most other implementations, the return value from <b>brk</b>() is the same; this return value was also specified in SUSv2.) However, the actual Linux system call returns the new program break on success. On failure, the system call returns the current break. The glibc wrapper function does some work (i.e., checks whether the new break is less than <i>addr</i>) to provide the 0 and -1 return values described above.</p>
<p>On Linux, <b>sbrk</b>() is implemented as a library function that uses the <b>brk</b>() system call, and does some internal bookkeeping so that it can return the old break value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/3-end/">end</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p>
