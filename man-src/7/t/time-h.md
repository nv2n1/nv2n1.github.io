---
title: "time.h(7)"
name: "time-h"
section: "7"
letter: "t"
url: "/docs/linux/man/7-time-h/"
description: "time.h – time types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>time.h – time types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Applications shall define the appropriate feature test macro (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>) to enable the visibility of these symbols in this header.</p>
<p>The <i>&lt;time.h&gt;</i> header shall define the <b>clock_t</b>, <b>size_t</b>, <b>time_t</b>, types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;time.h&gt;</i> header shall define the <b>clockid_t</b> and <b>timer_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;time.h&gt;</i> header shall define the <b>locale_t</b> type as described in <i>&lt;locale.h&gt;</i>.</p>
<p>The <i>&lt;time.h&gt;</i> header shall define the <b>pid_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The tag <b>sigevent</b> shall be declared as naming an incomplete structure type, the contents of which are described in the <i>&lt;signal.h&gt;</i> header.</p>
<p>The <i>&lt;time.h&gt;</i> header shall declare the <b>tm</b> structure, which shall include at least the following members:</p>
 <pre>int    tm_sec   Seconds [0,60].
int    tm_min   Minutes [0,59].
int    tm_hour  Hour [0,23].
int    tm_mday  Day of month [1,31].
int    tm_mon   Month of year [0,11].
int    tm_year  Years since 1900.
int    tm_wday  Day of week [0,6] (Sunday =0).
int    tm_yday  Day of year [0,365].
int    tm_isdst Daylight Savings flag.</pre> <p>The value of <i>tm_isdst</i> shall be positive if Daylight Savings Time is in effect, 0 if Daylight Savings Time is not in effect, and negative if the information is not available.</p>
<p>The <i>&lt;time.h&gt;</i> header shall declare the <b>timespec</b> structure, which shall include at least the following members:</p>
 <pre>time_t  tv_sec    Seconds.
long    tv_nsec   Nanoseconds.</pre> <p>The <i>&lt;time.h&gt;</i> header shall also declare the <b>itimerspec</b> structure, which shall include at least the following members:</p>
 <pre>struct timespec  it_interval  Timer period.
struct timespec  it_value     Timer expiration.</pre> <p>The <i>&lt;time.h&gt;</i> header shall define the following macros:</p>
<dl> 
<dt>NULL</dt> 
<dd>As described in <i>&lt;stddef.h&gt;</i>.</dd> 
<dt>CLOCKS_PER_SEC</dt> 
<dd>A number used to convert the value returned by the <i>clock</i>() function into seconds. The value shall be an expression with type <b>clock_t</b>. The value of CLOCKS_PER_SEC shall be 1 million on XSI-conformant systems. However, it may be variable on other systems, and it should not be assumed that CLOCKS_PER_SEC is a compile-time constant.</dd>
</dl>
<p>The <i>&lt;time.h&gt;</i> header shall define the following symbolic constants. The values shall have a type that is assignment-compatible with <b>clockid_t</b>.</p>
<dl> 
<dt>CLOCK_MONOTONIC</dt> 
<dd>The identifier for the system-wide monotonic clock, which is defined as a clock measuring real time, whose value cannot be set via <i>clock_settime</i>() and which cannot have negative clock jumps. The maximum possible clock jump shall be implementation-defined.</dd> 
<dt>CLOCK_PROCESS_CPUTIME_ID</dt> 
<dd>The identifier of the CPU-time clock associated with the process making a <i>clock</i>() or <i>timer*</i>() function call.</dd> 
<dt>CLOCK_REALTIME</dt> 
<dd>The identifier of the system-wide clock measuring real time.</dd> 
<dt>CLOCK_THREAD_CPUTIME_ID</dt> 
<dd>The identifier of the CPU-time clock associated with the thread making a <i>clock</i>() or <i>timer*</i>() function call.</dd>
</dl>
<p>The <i>&lt;time.h&gt;</i> header shall define the following symbolic constant:</p>
<dl> 
<dt>TIMER_ABSTIME</dt> 
<dd>Flag indicating time is absolute. For functions taking timer objects, this refers to the clock associated with the timer.</dd>
</dl>
<p>The <i>&lt;time.h&gt;</i> header shall provide a declaration or definition for <i>getdate_err</i>. The <i>getdate_err</i> symbol shall expand to an expression of type <b>int</b>. It is unspecified whether <i>getdate_err</i> is a macro or an identifier declared with external linkage, and whether or not it is a modifiable lvalue. If a macro definition is suppressed in order to access an actual object, or a program defines an identifier with the name <i>getdate_err</i>, the behavior is undefined.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>char      *asctime(const struct tm *);
char      *asctime_r(const struct tm *restrict, char *restrict);
clock_t    clock(void);
int        clock_getcpuclockid(pid_t, clockid_t *);
int        clock_getres(clockid_t, struct timespec *);
int        clock_gettime(clockid_t, struct timespec *);
int        clock_nanosleep(clockid_t, int, const struct timespec *,
               struct timespec *);
int        clock_settime(clockid_t, const struct timespec *);
char      *ctime(const time_t *);
char      *ctime_r(const time_t *, char *);
double     difftime(time_t, time_t);
struct tm *getdate(const char *);
struct tm *gmtime(const time_t *);
struct tm *gmtime_r(const time_t *restrict, struct tm *restrict);
struct tm *localtime(const time_t *);
struct tm *localtime_r(const time_t *restrict, struct tm *restrict);
time_t     mktime(struct tm *);
int        nanosleep(const struct timespec *, struct timespec *);
size_t     strftime(char *restrict, size_t, const char *restrict,
           const struct tm *restrict);
size_t     strftime_l(char *restrict, size_t, const char *restrict,
               const struct tm *restrict, locale_t);
char      *strptime(const char *restrict, const char *restrict,
               struct tm *restrict);
time_t     time(time_t *);
int        timer_create(clockid_t, struct sigevent *restrict,
               timer_t *restrict);
int        timer_delete(timer_t);
int        timer_getoverrun(timer_t);
int        timer_gettime(timer_t, struct itimerspec *);
int        timer_settime(timer_t, int, const struct itimerspec *restrict,
               struct itimerspec *restrict);
void       tzset(void);</pre> <p>The <i>&lt;time.h&gt;</i> header shall declare the following as variables:</p>
 <pre>extern int    daylight;
extern long   timezone;
extern char  *tzname[];</pre> <p>Inclusion of the <i>&lt;time.h&gt;</i> header may make visible all symbols from the <i>&lt;signal.h&gt;</i> header.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The range [0,60] for <i>tm_sec</i> allows for the occasional leap second.</p>
<p><i>tm_year</i> is a signed value; therefore, years before 1900 may be represented.</p>
<p>To obtain the number of clock ticks per second returned by the <i>times</i>() function, applications should call <i>sysconf</i>(_SC_CLK_TCK).</p> <h2>RATIONALE</h2>
<p>The range [0,60] seconds allows for positive or negative leap seconds. The formal definition of UTC does not permit double leap seconds, so all mention of double leap seconds has been removed, and the range shortened from the former [0,61] seconds seen in earlier versions of this standard.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;locale.h&gt;</b></i>, <i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;stddef.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.2</i>, <i>The Compilation Environment</i>, <i><i>asctime</i>()</i>, <i><i>clock</i>()</i>, <i><i>clock_getcpuclockid</i>()</i>, <i><i>clock_getres</i>()</i>, <i><i>clock_nanosleep</i>()</i>, <i><i>ctime</i>()</i>, <i><i>difftime</i>()</i>, <i><i>getdate</i>()</i>, <i><i>gmtime</i>()</i>, <i><i>localtime</i>()</i>, <i><i>mktime</i>()</i>, <i><i>mq_receive</i>()</i>, <i><i>mq_send</i>()</i>, <i><i>nanosleep</i>()</i>, <i><i>pthread_getcpuclockid</i>()</i>, <i><i>pthread_mutex_timedlock</i>()</i>, <i><i>pthread_rwlock_timedrdlock</i>()</i>, <i><i>pthread_rwlock_timedwrlock</i>()</i>, <i><i>sem_timedwait</i>()</i>, <i><i>strftime</i>()</i>, <i><i>strptime</i>()</i>, <i><i>sysconf</i>()</i>, <i><i>time</i>()</i>, <i><i>timer_create</i>()</i>, <i><i>timer_delete</i>()</i>, <i><i>timer_getoverrun</i>()</i>, <i><i>tzset</i>()</i>, <i><i>utime</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
