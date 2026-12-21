---

title: "gettimeofday(2)"
name: "gettimeofday"
section: "2"
letter: "g"
url: "/docs/linux/man/2-gettimeofday/"
description: "gettimeofday, settimeofday – get / set time"
---

<p>gettimeofday, settimeofday – get / set time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
[[deprecated]]
int gettimeofday(struct timeval *restrict tv,
                 struct timezone *_Nullable restrict tz);
[[deprecated]]
int settimeofday(const struct timeval *tv,
                 const struct timezone *_Nullable tz);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>settimeofday():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>gettimeofday</b>() and <b>settimeofday</b>() can get and set the time as well as a timezone.</p>
<p>The <i>tv</i> argument is a <i>struct timeval</i> (as specified in <i>&lt;sys/time.h&gt;</i>):</p>

<pre>struct timeval {
    time_t      tv_sec;     /* seconds */
    suseconds_t tv_usec;    /* microseconds */
};
</pre><p>and gives the number of seconds and microseconds since the Epoch (see <b><a href="/docs/linux/man/2-time/">time</a></b>(2)).</p>
<p>The <i>tz</i> argument is a <i>struct timezone</i>:</p>

<pre>struct timezone {
    int tz_minuteswest;     /* minutes west of Greenwich */
    int tz_dsttime;         /* type of DST correction */
};
</pre><p>If either <i>tv</i> or <i>tz</i> is NULL, the corresponding structure is not set or returned. (However, compilation warnings will result if <i>tv</i> is NULL.)</p>
<p>The use of the <i>timezone</i> structure is obsolete; the <i>tz</i> argument should normally be specified as NULL. See VERSIONS.</p>
<p>Under Linux, there are some peculiar &quot;warp clock&quot; semantics associated with the <b>settimeofday</b>() system call if on the very first call (after booting) that has a non-NULL <i>tz</i> argument, the <i>tv</i> argument is NULL and the <i>tz_minuteswest</i> field is nonzero. (The <i>tz_dsttime</i> field should be zero for this case.) In such a case it is assumed that the CMOS clock is on local time, and that it has to be incremented by this amount to get UTC system time. No doubt it is a bad idea to use this feature.</p> <h2>RETURN VALUE</h2>
<p><b>gettimeofday</b>() and <b>settimeofday</b>() return 0 for success. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>One of <i>tv</i> or <i>tz</i> pointed outside the accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>settimeofday</b>()): <i>timezone</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>settimeofday</b>()): <i>tv.tv_sec</i> is negative or <i>tv.tv_usec</i> is outside the range [0, 999,999].</dd> 
<dt><b>EINVAL</b> (since Linux 4.3)</dt> 
<dd>(<b>settimeofday</b>()): An attempt was made to set the time to a value less than the current value of the <b>CLOCK_MONOTONIC</b> clock (see <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process has insufficient privilege to call <b>settimeofday</b>(); under Linux the <b>CAP_SYS_TIME</b> capability is required.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>On some architectures, an implementation of <b>gettimeofday</b>() is provided in the <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7).</p>
<p>The kernel accepts NULL for both <i>tv</i> and <i>tz</i>. The timezone argument is ignored by glibc and musl, and not passed to/from the kernel. Android's bionic passes the timezone argument to/from the kernel, but Android does not update the kernel timezone based on the device timezone in Settings, so the kernel's timezone is typically UTC.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4. SUSv1 and POSIX.1-2001 XSI described <b>gettimeofday</b>() but not <b>settimeofday</b>(). POSIX.1-2008 XSI marked <b>gettimeofday</b>() as obsolete, recommending the use of <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) instead. Likewise, <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2) should be used instead of <b>settimeofday</b>(). POSIX.1-2024 removed <b>gettimeofday</b>().</p>
<p>Traditionally, the fields of <i>struct timeval</i> were of type <i>long</i>.</p> <h3>The tz_dsttime field</h3>
<p>On a non-Linux kernel, with glibc, the <i>tz_dsttime</i> field of <i>struct timezone</i> will be set to a nonzero value by <b>gettimeofday</b>() if the current timezone has ever had or will have a daylight saving rule applied. In this sense it exactly mirrors the meaning of <b><a href="/docs/linux/man/3-daylight/">daylight</a></b>(3) for the current zone. On Linux, with glibc, the setting of the <i>tz_dsttime</i> field of <i>struct timezone</i> has never been used by <b>settimeofday</b>() or <b>gettimeofday</b>(). Thus, the following is purely of historical interest.</p>
<p>On old systems, the field <i>tz_dsttime</i> contains a symbolic constant (values are given below) that indicates in which part of the year Daylight Saving Time is in force. (Note: this value is constant throughout the year: it does not indicate that DST is in force, it just selects an algorithm.) The daylight saving time algorithms defined are as follows:</p>

<pre><b>DST_NONE</b>     /* not on DST */
<b>DST_USA</b>      /* USA style DST */
<b>DST_AUST</b>     /* Australian style DST */
<b>DST_WET</b>      /* Western European DST */
<b>DST_MET</b>      /* Middle European DST */
<b>DST_EET</b>      /* Eastern European DST */
<b>DST_CAN</b>      /* Canada */
<b>DST_GB</b>       /* Great Britain and Eire */
<b>DST_RUM</b>      /* Romania */
<b>DST_TUR</b>      /* Turkey */
<b>DST_AUSTALT</b>  /* Australian style with shift in 1986 */
</pre><p>Of course, it turned out that the period in which Daylight Saving Time is in force cannot be given by a simple algorithm, one per country; indeed, this period is determined by unpredictable political decisions. So this method of representing timezones has been abandoned.</p> <h2>NOTES</h2>
<p>The time returned by <b>gettimeofday</b>() <i>is</i> affected by discontinuous jumps in the system time (e.g., if the system administrator manually changes the system time). If you need a monotonically increasing clock, see <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2).</p>
<p>Macros for operating on <i>timeval</i> structures are described in <b><a href="/docs/linux/man/3-timeradd/">timeradd</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-ftime/">ftime</a></b>(3), <b><a href="/docs/linux/man/3-timeradd/">timeradd</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7), <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8)</p>
