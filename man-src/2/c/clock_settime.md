---

title: "clock_settime(2)"
name: "clock_settime"
section: "2"
letter: "c"
url: "/docs/linux/man/2-clock_settime/"
description: "clock_getres, clock_gettime, clock_settime – clock and time functions"
---

<p>clock_getres, clock_gettime, clock_settime – clock and time functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>), since glibc 2.17</p>
<p>Before glibc 2.17, Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
int clock_getres(clockid_t clockid, struct timespec *_Nullable res);
int clock_gettime(clockid_t clockid, struct timespec *tp);
int clock_settime(clockid_t clockid, const struct timespec *tp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>clock_getres(), clock_gettime(), clock_settime():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199309L</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>clock_getres</b>() finds the resolution (precision) of the specified clock <i>clockid</i>, and, if <i>res</i> is non-NULL, stores it in the <i>struct timespec</i> pointed to by <i>res</i>. The resolution of clocks depends on the implementation and cannot be configured by a particular process. If the time value pointed to by the argument <i>tp</i> of <b>clock_settime</b>() is not a multiple of <i>res</i>, then it is truncated to a multiple of <i>res</i>.</p>
<p>The functions <b>clock_gettime</b>() and <b>clock_settime</b>() retrieve and set the time of the specified clock <i>clockid</i>.</p>
<p>The <i>res</i> and <i>tp</i> arguments are <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structures.</p>
<p>The <i>clockid</i> argument is the identifier of the particular clock on which to act. A clock may be system-wide and hence visible for all processes, or per-process if it measures time only within a single process.</p>
<p>All implementations support the system-wide real-time clock, which is identified by <b>CLOCK_REALTIME</b>. Its time represents seconds and nanoseconds since the Epoch. When its time is changed, timers for a relative interval are unaffected, but timers for an absolute point in time are affected.</p>
<p>More clocks may be implemented. The interpretation of the corresponding time values and the effect on timers is unspecified.</p>
<p>Sufficiently recent versions of glibc and the Linux kernel support the following clocks:</p>
<dl> 
<dt><b>CLOCK_REALTIME</b></dt> 
<dd>A settable system-wide clock that measures real (i.e., wall-clock) time. Setting this clock requires appropriate privileges. This clock is affected by discontinuous jumps in the system time (e.g., if the system administrator manually changes the clock), and by frequency adjustments performed by NTP and similar applications via <b><a href="/docs/linux/man/3-adjtime/">adjtime</a></b>(3), <b><a href="/docs/linux/man/2-adjtimex/">adjtimex</a></b>(2), <b><a href="/docs/linux/man/2-clock_adjtime/">clock_adjtime</a></b>(2), and <b><a href="/docs/linux/man/3-ntp_adjtime/">ntp_adjtime</a></b>(3). This clock normally counts the number of seconds since 1970-01-01 00:00:00 Coordinated Universal Time (UTC) except that it ignores leap seconds; near a leap second it is typically adjusted by NTP to stay roughly in sync with UTC.</dd> 
<dt><b>CLOCK_REALTIME_ALARM</b> (since Linux 3.0; Linux-specific)</dt> 
<dd>Like <b>CLOCK_REALTIME</b>, but settable only indirectly by setting <b>CLOCK_REALTIME</b>, and behaves differently if the system is suspended. See <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2).</dd> 
<dt><b>CLOCK_REALTIME_COARSE</b> (since Linux 2.6.32; Linux-specific)</dt> 
<dd>A faster but less precise version of <b>CLOCK_REALTIME</b>. It is settable only indirectly by setting <b>CLOCK_REALTIME</b>. Use when you need very fast, but not fine-grained timestamps. Requires per-architecture support, and probably also architecture support for this flag in the <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7).</dd> 
<dt><b>CLOCK_TAI</b> (since Linux 3.10; Linux-specific)</dt> 
<dd>A system-wide clock derived from wall-clock time but counting leap seconds. This clock does not experience clock adjustments caused by inserting leap seconds as <b>CLOCK_REALTIME</b> does. It counts seconds since 1970-01-01 00:00 TAI (1969-12-31 23:59:50 UTC), so its epoch is ten seconds before <b>CLOCK_REALTIME</b>'s. However, its implementation requires help from NTP, and if that help is not available it behaves like <b>CLOCK_REALTIME</b> instead.</dd>
<dd>Its relationship to <b>CLOCK_REALTIME</b> for timestamps before 1972 is only approximate, as the leap second regime was introduced on 1972-01-01. Because leap seconds are planned to be discontinued, its value from now on will likely remain exactly 37 seconds greater than <b>CLOCK_REALTIME</b>'s for many years, after which its offset from <b>CLOCK_REALTIME</b>'s will likely be adjusted by some other mechanism as yet unspecified. It is settable only indirectly by setting <b>CLOCK_REALTIME</b>.</dd> 
 
<dd>The acronym TAI stands for the French &quot;temps atomique international&quot;, or International Atomic Time.</dd></dl>
<dl> 
<dt><b>CLOCK_MONOTONIC</b></dt> 
<dd>A nonsettable system-wide clock that represents monotonic time since—as described by POSIX—&quot;some unspecified point in the past&quot;. On Linux, that point corresponds to the number of seconds that the system has been running since it was booted.</dd>
<dd>The <b>CLOCK_MONOTONIC</b> clock is not affected by discontinuous jumps in the system time (e.g., if the system administrator manually changes the clock), but is affected by frequency adjustments. This clock does not count time that the system is suspended. All <b>CLOCK_MONOTONIC</b> variants guarantee that the time returned by consecutive calls will not go backwards, but successive calls may—depending on the architecture—return identical (not-increased) time values.</dd></dl>
<dl> 
<dt><b>CLOCK_MONOTONIC_COARSE</b> (since Linux 2.6.32; Linux-specific)</dt> 
<dd>A faster but less precise version of <b>CLOCK_MONOTONIC</b>. Use when you need very fast, but not fine-grained timestamps. Requires per-architecture support, and probably also architecture support for this flag in the <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7).</dd> 
<dt><b>CLOCK_MONOTONIC_RAW</b> (since Linux 2.6.28; Linux-specific)</dt> 
<dd>Similar to <b>CLOCK_MONOTONIC</b>, but provides access to a raw hardware-based time that is not subject to frequency adjustments. This clock does not count time that the system is suspended.</dd> 
<dt><b>CLOCK_BOOTTIME</b> (since Linux 2.6.39; Linux-specific)</dt> 
<dd>A nonsettable system-wide clock that is identical to <b>CLOCK_MONOTONIC</b>, except that it also includes any time that the system is suspended. This allows applications to get a suspend-aware monotonic clock without having to deal with the complications of <b>CLOCK_REALTIME</b>, which may have discontinuities if the time is changed using <b><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></b>(2) or similar.</dd> 
<dt><b>CLOCK_BOOTTIME_ALARM</b> (since Linux 3.0; Linux-specific)</dt> 
<dd>Like <b>CLOCK_BOOTTIME</b>, but behaves differently if the system is suspended. See <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2).</dd> 
<dt><b>CLOCK_PROCESS_CPUTIME_ID</b> (since Linux 2.6.12)</dt> 
<dd>This clock measures CPU time consumed by this process (i.e., CPU time consumed by all threads in the process). On Linux, this clock is not settable.</dd> 
<dt><b>CLOCK_THREAD_CPUTIME_ID</b> (since Linux 2.6.12)</dt> 
<dd>This clock measures CPU time consumed by this thread. On Linux, this clock is not settable.</dd>
</dl>
<p>Linux also implements dynamic clock instances as described below.</p> <h3>Dynamic clocks</h3>
<p>In addition to the hard-coded System-V style clock IDs described above, Linux also supports POSIX clock operations on certain character devices. Such devices are called &quot;dynamic&quot; clocks, and are supported since Linux 2.6.39.</p>
<p>Using the appropriate macros, open file descriptors may be converted into clock IDs and passed to <b>clock_gettime</b>(), <b>clock_settime</b>(), and <b><a href="/docs/linux/man/2-clock_adjtime/">clock_adjtime</a></b>(2). The following example shows how to convert a file descriptor into a dynamic clock ID.</p>

<pre>#define CLOCKFD 3
#define FD_TO_CLOCKID(fd)   ((~(clockid_t) (fd) &lt;&lt; 3) | CLOCKFD)
#define CLOCKID_TO_FD(clk)  ((unsigned int) ~((clk) &gt;&gt; 3))
struct timespec ts;
clockid_t clkid;
int fd;
fd = open(&quot;/dev/ptp0&quot;, O_RDWR);
clkid = FD_TO_CLOCKID(fd);
clock_gettime(clkid, &amp;ts);
</pre><h2>RETURN VALUE</h2>
<p><b>clock_gettime</b>(), <b>clock_settime</b>(), and <b>clock_getres</b>() return 0 for success. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd><b>clock_settime</b>() does not have write permission for the dynamic POSIX clock device indicated.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>tp</i> points outside the accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>clockid</i> specified is invalid for one of two reasons. Either the System-V style hard coded positive value is out of range, or the dynamic clock ID does not refer to a valid instance of a clock object.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>clock_settime</b>()): <i>tp.tv_sec</i> is negative or <i>tp.tv_nsec</i> is outside the range [0, 999,999,999].</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>clockid</i> specified in a call to <b>clock_settime</b>() is not a settable clock.</dd> 
<dt><b>EINVAL</b> (since Linux 4.3)</dt> 
<dd>A call to <b>clock_settime</b>() with a <i>clockid</i> of <b>CLOCK_REALTIME</b> attempted to set the time to a value less than the current value of the <b>CLOCK_MONOTONIC</b> clock.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>The hot-pluggable device (like USB for example) represented by a dynamic <i>clk_id</i> has disappeared after its character device was opened.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>The operation is not supported by the dynamic POSIX clock device specified.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The timestamp would not fit in <i>time_t</i> range. This can happen if an executable with 32-bit <i>time_t</i> is run on a 64-bit kernel when the time is 2038-01-19 03:14:08 UTC or later. However, when the system time is out of <i>time_t</i> range in other situations, the behavior is undefined.</dd> 
<dt><b>EPERM</b></dt> 
<dd><b>clock_settime</b>() does not have permission to set the clock indicated.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>clock_getres (), clock_gettime (), clock_settime ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>POSIX.1 specifies the following:</p> <p>Setting the value of the <b>CLOCK_REALTIME</b> clock via <b>clock_settime</b>() shall have no effect on threads that are blocked waiting for a relative time service based upon this clock, including the <b>nanosleep</b>() function; nor on the expiration of relative timers based upon this clock. Consequently, these time services shall expire when the requested relative interval elapses, independently of the new or old value of the clock.</p> <p>According to POSIX.1-2001, a process with &quot;appropriate privileges&quot; may set the <b>CLOCK_PROCESS_CPUTIME_ID</b> and <b>CLOCK_THREAD_CPUTIME_ID</b> clocks using <b>clock_settime</b>(). On Linux, these clocks are not settable (i.e., no process has &quot;appropriate privileges&quot;).</p> <h3>C library/kernel differences</h3>
<p>On some architectures, an implementation of <b>clock_gettime</b>() is provided in the <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1996, Linux 2.6.</p>
<p>On POSIX systems on which these functions are available, the symbol <b>_POSIX_TIMERS</b> is defined in <i>&lt;unistd.h&gt;</i> to a value greater than 0. POSIX.1-2008 makes these functions mandatory.</p>
<p>The symbols <b>_POSIX_MONOTONIC_CLOCK</b>, <b>_POSIX_CPUTIME</b>, <b>_POSIX_THREAD_CPUTIME</b> indicate that <b>CLOCK_MONOTONIC</b>, <b>CLOCK_PROCESS_CPUTIME_ID</b>, <b>CLOCK_THREAD_CPUTIME_ID</b> are available. (See also <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3).)</p>
<p>POSIX.1-2024 made <b>CLOCK_MONOTONIC</b> mandatory.</p> <h3>Historical note for SMP systems</h3>
<p>Before Linux added kernel support for <b>CLOCK_PROCESS_CPUTIME_ID</b> and <b>CLOCK_THREAD_CPUTIME_ID</b>, glibc implemented these clocks on many platforms using timer registers from the CPUs (TSC on i386, AR.ITC on Itanium). These registers may differ between CPUs and as a consequence these clocks may return <b>bogus results</b> if a process is migrated to another CPU.</p>
<p>If the CPUs in an SMP system have different clock sources, then there is no way to maintain a correlation between the timer registers since each CPU will run at a slightly different frequency. If that is the case, then <i>clock_getcpuclockid(0)</i> will return <b>ENOENT</b> to signify this condition. The two clocks will then be useful only if it can be ensured that a process stays on a certain CPU.</p>
<p>The processors in an SMP system do not start all at exactly the same time and therefore the timer registers are typically running at an offset. Some architectures include code that attempts to limit these offsets on bootup. However, the code cannot guarantee to accurately tune the offsets. glibc contains no provisions to deal with these offsets (unlike the Linux Kernel). Typically these offsets are small and therefore the effects may be negligible in most cases.</p>
<p>Since glibc 2.4, the wrapper functions for the system calls described in this page avoid the abovementioned problems by employing the kernel implementation of <b>CLOCK_PROCESS_CPUTIME_ID</b> and <b>CLOCK_THREAD_CPUTIME_ID</b>, on systems that provide such an implementation (i.e., Linux 2.6.12 and later).</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>clock_gettime</b>() and <b>clock_getres</b>() with various clocks. This is an example of what we might see when running the program:</p>

<pre>$<b> ./clock_times x</b>;
CLOCK_REALTIME : 1585985459.446 (18356 days +  7h 30m 59s)
     resolution:          0.000000001
CLOCK_TAI      : 1585985496.447 (18356 days +  7h 31m 36s)
     resolution:          0.000000001
CLOCK_MONOTONIC:      52395.722 (14h 33m 15s)
     resolution:          0.000000001
CLOCK_BOOTTIME :      72691.019 (20h 11m 31s)
     resolution:          0.000000001
</pre><h3>Program source</h3>

<pre>/* clock_times.c
   Licensed under GNU General Public License v2 or later.
*/
#define _XOPEN_SOURCE 600
#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;time.h&gt;
#define SECS_IN_DAY (24 * 60 * 60)
static void
displayClock(clockid_t clock, const char *name, bool showRes)
{
    long             days;
    struct timespec  ts;
    if (clock_gettime(clock, &amp;ts) == -1) {
        perror(&quot;clock_gettime&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;%-15s: %10jd.%03ld (&quot;, name,
           (intmax_t) ts.tv_sec, ts.tv_nsec / 1000000);
    days = ts.tv_sec / SECS_IN_DAY;
    if (days &gt; 0)
        printf(&quot;%ld days + &quot;, days);
    printf(&quot;%2dh %2dm %2ds&quot;,
           (int) (ts.tv_sec % SECS_IN_DAY) / 3600,
           (int) (ts.tv_sec % 3600) / 60,
           (int) ts.tv_sec % 60);
    printf(&quot;)\n&quot;);
    if (clock_getres(clock, &amp;ts) == -1) {
        perror(&quot;clock_getres&quot;);
        exit(EXIT_FAILURE);
    }
    if (showRes)
        printf(&quot;     resolution: %10jd.%09ld\n&quot;,
               (intmax_t) ts.tv_sec, ts.tv_nsec);
}
int
main(int argc, char *[])
{
    bool showRes = argc &gt; 1;
    displayClock(CLOCK_REALTIME, &quot;CLOCK_REALTIME&quot;, showRes);
#ifdef CLOCK_TAI
    displayClock(CLOCK_TAI, &quot;CLOCK_TAI&quot;, showRes);
#endif
    displayClock(CLOCK_MONOTONIC, &quot;CLOCK_MONOTONIC&quot;, showRes);
#ifdef CLOCK_BOOTTIME
    displayClock(CLOCK_BOOTTIME, &quot;CLOCK_BOOTTIME&quot;, showRes);
#endif
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-adjtime/">adjtime</a></b>(3), <b><a href="/docs/linux/man/3-clock_getcpuclockid/">clock_getcpuclockid</a></b>(3), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-ftime/">ftime</a></b>(3), <b><a href="/docs/linux/man/3-pthread_getcpuclockid/">pthread_getcpuclockid</a></b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7), <b><a href="/docs/linux/man/7-time_namespaces/">time_namespaces</a></b>(7), <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7), <b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8)</p>
