---

title: "time(2)"
name: "time"
section: "2"
letter: "t"
url: "/docs/linux/man/2-time/"
description: "time – get time in seconds"
---

<p>time – get time in seconds</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
time_t time(time_t *_Nullable tloc);</code></pre><h2>DESCRIPTION</h2>
<p><b>time</b>() returns the time as the number of seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).</p>
<p>If <i>tloc</i> is non-NULL, the return value is also stored in the memory pointed to by <i>tloc</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, the value of time in seconds since the Epoch is returned. On error, <i>((time_t) -1)</i> is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The time cannot be represented as a <i>time_t</i> value. This can happen if an executable with 32-bit <i>time_t</i> is run on a 64-bit kernel when the time is 2038-01-19 03:14:08 UTC or later. However, when the system time is out of <i>time_t</i> range in other situations, the behavior is undefined.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>tloc</i> points outside your accessible address space (but see BUGS).</dd>
<dd>On systems where the C library <b>time</b>() wrapper function invokes an implementation provided by the <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7) (so that there is no trap into the kernel), an invalid address may instead trigger a <b>SIGSEGV</b> signal.</dd></dl> <h2>VERSIONS</h2>
<p>POSIX.1 defines <i>seconds since the Epoch</i> using a formula that approximates the number of seconds between a specified time and the Epoch. This formula takes account of the facts that all years that are evenly divisible by 4 are leap years, but years that are evenly divisible by 100 are not leap years unless they are also evenly divisible by 400, in which case they are leap years. This value is not the same as the actual number of seconds between the time and the Epoch, because of leap seconds and because system clocks are not required to be synchronized to a standard reference. Linux systems normally follow the POSIX requirement that this value ignore leap seconds, so that conforming systems interpret it consistently; see POSIX.1-2018 Rationale A.4.16.</p>
<p>Applications intended to run after 2038 should use ABIs with <i>time_t</i> wider than 32 bits; see <b><a href="/docs/linux/man/3-time_t/">time_t</a></b>(3type).</p> <h3>C library/kernel differences</h3>
<p>On some architectures, an implementation of <b>time</b>() is provided in the <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7).</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD, C89, POSIX.1-2001, V7.</p> <h2>BUGS</h2>
<p>Error returns from this system call are indistinguishable from successful reports that the time is a few seconds <i>before</i> the Epoch, so the C library wrapper function never sets <i>errno</i> as a result of this call.</p>
<p>The <i>tloc</i> argument is obsolescent and should always be NULL in new code. When <i>tloc</i> is NULL, the call cannot fail.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-ftime/">ftime</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7), <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7)</p>
