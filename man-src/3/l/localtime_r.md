---

title: "localtime_r(3)"
name: "localtime_r"
section: "3"
letter: "l"
url: "/docs/linux/man/3-localtime_r/"
description: "asctime, ctime, gmtime, localtime, mktime, asctime_r, ctime_r, gmtime_r, localtime_r – transform date and time to broken-down time or ASCII"
---

<p>asctime, ctime, gmtime, localtime, mktime, asctime_r, ctime_r, gmtime_r, localtime_r – transform date and time to broken-down time or ASCII</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
char *asctime(const struct tm *tm);
char *asctime_r(const struct tm *restrict tm,
                    char buf[restrict 26]);
char *ctime(const time_t *timep);
char *ctime_r(const time_t *restrict timep,
                    char buf[restrict 26]);
struct tm *gmtime(const time_t *timep);
struct tm *gmtime_r(const time_t *restrict timep,
                    struct tm *restrict result);
struct tm *localtime(const time_t *timep);
struct tm *localtime_r(const time_t *restrict timep,
                    struct tm *restrict result);
time_t mktime(struct tm *tm);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>asctime_r(), ctime_r(), gmtime_r(), localtime_r():</p><pre><code>    _POSIX_C_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ctime</b>(), <b>gmtime</b>(), and <b>localtime</b>() functions all take an argument of data type <i>time_t</i>, which represents calendar time. When interpreted as an absolute time value, it represents the number of seconds elapsed since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).</p>
<p>The <b>asctime</b>() and <b>mktime</b>() functions both take an argument representing broken-down time, which is a representation separated into year, month, day, and so on.</p>
<p>Broken-down time is stored in the structure <i>tm</i>, described in <b><a href="/docs/linux/man/3-tm/">tm</a></b>(3type).</p>
<p>The call <b>ctime(</b><i>t</i><b>)</b> is equivalent to <i>asctime(localtime(t))</i>. It converts the calendar time <i>t</i> into a null-terminated string of the form</p>

<pre>&quot;Wed Jun 30 21:49:08 1993\n&quot;
</pre><p>The abbreviations for the days of the week are &quot;Sun&quot;, &quot;Mon&quot;, &quot;Tue&quot;, &quot;Wed&quot;, &quot;Thu&quot;, &quot;Fri&quot;, and &quot;Sat&quot;. The abbreviations for the months are &quot;Jan&quot;, &quot;Feb&quot;, &quot;Mar&quot;, &quot;Apr&quot;, &quot;May&quot;, &quot;Jun&quot;, &quot;Jul&quot;, &quot;Aug&quot;, &quot;Sep&quot;, &quot;Oct&quot;, &quot;Nov&quot;, and &quot;Dec&quot;. The return value points to a statically allocated string which might be overwritten by subsequent calls to any of the date and time functions. The function also sets the external variables <i>tzname</i>, <i>timezone</i>, and <i>daylight</i> as if it called <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3). The reentrant version <b>ctime_r</b>() does the same, but stores the string in a user-supplied buffer which should have room for at least 26 bytes. It need not set <i>tzname</i>, <i>timezone</i>, and <i>daylight</i>.</p>
<p>The <b>gmtime</b>() function converts the calendar time <i>timep</i> to broken-down time representation, expressed in Coordinated Universal Time (UTC). It may return NULL when the year does not fit into an integer. The return value points to a statically allocated struct which might be overwritten by subsequent calls to any of the date and time functions. The <b>gmtime_r</b>() function does the same, but stores the data in a user-supplied struct.</p>
<p>The <b>localtime</b>() function converts the calendar time <i>timep</i> to broken-down time representation, expressed relative to the user's specified timezone. The function also sets the external variables <i>tzname</i>, <i>timezone</i>, and <i>daylight</i> as if it called <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3). The return value points to a statically allocated struct which might be overwritten by subsequent calls to any of the date and time functions. The <b>localtime_r</b>() function does the same, but stores the data in a user-supplied struct. It need not set <i>tzname</i>, <i>timezone</i>, and <i>daylight</i>.</p>
<p>The <b>asctime</b>() function converts the broken-down time value <i>tm</i> into a null-terminated string with the same format as <b>ctime</b>(). The return value points to a statically allocated string which might be overwritten by subsequent calls to any of the date and time functions. The <b>asctime_r</b>() function does the same, but stores the string in a user-supplied buffer which should have room for at least 26 bytes.</p>
<p>The <b>mktime</b>() function converts a broken-down time structure, expressed as local time, to calendar time representation. The function ignores the values supplied by the caller in the <i>tm_wday</i> and <i>tm_yday</i> fields. The value specified in the <i>tm_isdst</i> field informs <b>mktime</b>() whether or not daylight saving time (DST) is in effect for the time supplied in the <i>tm</i> structure: a positive value means DST is in effect; zero means that DST is not in effect; and a negative value means that <b>mktime</b>() should (use timezone information and system databases to) attempt to determine whether DST is in effect at the specified time. See <b><a href="/docs/linux/man/3-timegm/">timegm</a></b>(3) for a UTC equivalent of this function.</p>
<p>The <b>mktime</b>() function modifies the fields of the <i>tm</i> structure as follows: <i>tm_wday</i> and <i>tm_yday</i> are set to values determined from the contents of the other fields; if structure members are outside their valid interval, they will be normalized (so that, for example, 40 October is changed into 9 November); <i>tm_isdst</i> is set (regardless of its initial value) to a positive value or to 0, respectively, to indicate whether DST is or is not in effect at the specified time. The function also sets the external variables <i>tzname</i>, <i>timezone</i>, and <i>daylight</i> as if it called <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3).</p>
<p>If the specified broken-down time cannot be represented as calendar time (seconds since the Epoch), <b>mktime</b>() returns <i>(time_t) -1</i> and does not alter the members of the broken-down time structure.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>gmtime</b>() and <b>localtime</b>() return a pointer to a <i>struct tm</i>.</p>
<p>On success, <b>gmtime_r</b>() and <b>localtime_r</b>() return the address of the structure pointed to by <i>result</i>.</p>
<p>On success, <b>asctime</b>() and <b>ctime</b>() return a pointer to a string.</p>
<p>On success, <b>asctime_r</b>() and <b>ctime_r</b>() return a pointer to the string pointed to by <i>buf</i>.</p>
<p>On success, <b>mktime</b>() returns the calendar time (seconds since the Epoch), expressed as a value of type <i>time_t</i>.</p>
<p>On error, <b>mktime</b>() returns the value <i>(time_t) -1</i>, and leaves the <i>tm-&gt;tm_wday</i> member unmodified. The remaining functions return NULL on error. On error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The result cannot be represented.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>asctime ()</td> <td>Thread safety</td> <td>MT-Unsafe race:asctime locale</td> </tr> <tr> <td>asctime_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>ctime ()</td> <td>Thread safety</td> <td>MT-Unsafe race:tmbuf race:asctime env locale</td> </tr> <tr> <td>ctime_r (), gmtime_r (), localtime_r (), mktime ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr> <tr> <td>gmtime (), localtime ()</td> <td>Thread safety</td> <td>MT-Unsafe race:tmbuf env locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>POSIX doesn't specify the parameters of <b>ctime_r</b>() to be <i>restrict</i>; that is specific to glibc.</p>
<p>In many implementations, including glibc, a 0 in <i>tm_mday</i> is interpreted as meaning the last day of the preceding month.</p>
<p>According to POSIX.1, <b>localtime</b>() is required to behave as though <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3) was called, while <b>localtime_r</b>() does not have this requirement. For portable code, <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3) should be called before <b>localtime_r</b>().</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>asctime</b>()</dt> 
 
<dt><b>ctime</b>()</dt> 
 
<dt><b>gmtime</b>()</dt> 
 
<dt><b>localtime</b>()</dt> 
 
<dt><b>mktime</b>()</dt> 
<dd>C23, POSIX.1-2024.</dd> 
<dt><b>gmtime_r</b>()</dt> 
 
<dt><b>localtime_r</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>asctime_r</b>()</dt> 
 
<dt><b>ctime_r</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>gmtime</b>()</dt> 
 
<dt><b>localtime</b>()</dt> 
 
<dt><b>mktime</b>()</dt> 
<dd>C89, POSIX.1-1988.</dd> 
<dt><b>asctime</b>()</dt> 
 
<dt><b>ctime</b>()</dt> 
<dd>C89, POSIX.1-1988. Marked obsolescent in C23 and in POSIX.1-2008 (recommending <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)).</dd> 
<dt><b>gmtime_r</b>()</dt> 
 
<dt><b>localtime_r</b>()</dt> 
<dd>POSIX.1-1996.</dd> 
<dt><b>asctime_r</b>()</dt> 
 
<dt><b>ctime_r</b>()</dt> 
<dd>POSIX.1-1996. Marked obsolescent in POSIX.1-2008. Removed in POSIX.1-2024 (recommending <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)).</dd>
</dl> <h2>CAVEATS</h2> <h3>Thread safety</h3>
<p>The four functions <b>asctime</b>(), <b>ctime</b>(), <b>gmtime</b>(), and <b>localtime</b>() return a pointer to static data and hence are not thread-safe. The thread-safe versions, <b>asctime_r</b>(), <b>ctime_r</b>(), <b>gmtime_r</b>(), and <b>localtime_r</b>(), are specified by SUSv2.</p>
<p>POSIX.1 says: &quot;The <b>asctime</b>(), <b>ctime</b>(), <b>gmtime</b>(), and <b>localtime</b>() functions shall return values in one of two static objects: a broken-down time structure and an array of type <i>char</i>. Execution of any of the functions that return a pointer to one of these object types may overwrite the information in any object of the same type pointed to by the value returned from any previous call to any of them.&quot; This can occur in the glibc implementation.</p> <h3>mktime()</h3>
<p><i>(time_t) -1</i> can represent a valid time (one second before the Epoch). To determine whether <b>mktime</b>() failed, one must use the <i>tm-&gt;tm_wday</i> field. See the example program in EXAMPLES.</p>
<p>The handling of a non-negative <i>tm_isdst</i> in <b>mktime</b>() is poorly specified, and passing a value that is incorrect for the time specified yields unspecified results. Since <b>mktime</b>() is one of the few functions that knows when DST is in effect, providing a correct value may be difficult. One workaround for this is to call <b>mktime</b>() twice, once with <i>tm_isdst</i> set to zero, and once with <i>tm_isdst</i> set to a positive value, and discarding the results from the call that changes it. If neither call changes <i>tm_isdst</i> then the time specified probably happens during a fall-back period where DST begins or ends, and both results are valid but represent two different times. If both calls change it, that could indicate a fall-forward transition, or some other reason why the time specified does not exist.</p>
<p>The specification of time zones and daylight saving time are up to regional governments, change often, and may include discontinuities beyond <i>mktime</i>'s ability to document a result. For example, a change in the timezone definition may cause a clock time to be repeated or skipped without a corresponding DST change.</p> <h2>EXAMPLES</h2>
<p>The program below defines a wrapper that allows detecting invalid and ambiguous times, with <b>EINVAL</b> and <b>ENOTUNIQ</b>, respectively.</p>
<p>The following shell session shows sample runs of the program:</p>

<pre>$ <b>TZ=UTC ./a.out 1969 12 31 23 59 59 0</b>;
-1
$
$ <b>export TZ=Europe/Madrid</b>;
$
$ <b>./a.out 2147483647 2147483647 00 00 00 00 -1</b>;
a.out: mktime: Value too large for defined data type
$
$ <b>./a.out 2024 08 23 00 17 53 -1</b>;
1724365073
$ <b>./a.out 2024 08 23 00 17 53 0</b>;
a.out: my_mktime: Invalid argument
1724368673
$ <b>./a.out 2024 08 23 00 17 53 1</b>;
1724365073
$
$ <b>./a.out 2024 02 23 00 17 53 -1</b>;
1708643873
$ <b>./a.out 2024 02 23 00 17 53 0</b>;
1708643873
$ <b>./a.out 2024 02 23 00 17 53 1</b>;
a.out: my_mktime: Invalid argument
1708640273
$
$ <b>./a.out 2023 03 26 02 17 53 -1</b>;
a.out: my_mktime: Invalid argument
1679793473
$
$ <b>./a.out 2023 10 29 02 17 53 -1</b>;
a.out: my_mktime: Name not unique on network
1698542273
$ <b>./a.out 2023 10 29 02 17 53 0</b>;
1698542273
$ <b>./a.out 2023 10 29 02 17 53 1</b>;
1698538673
$
$ <b>./a.out 2023 02 29 12 00 00 -1</b>;
a.out: my_mktime: Invalid argument
1677668400
</pre> <h3>Program source: mktime.c</h3>

<pre>#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;time.h&gt;
#define is_signed(T)  ((T) -1 &lt; 1)
static time_t my_mktime(struct tm *tp);
int
main(int argc, char *argv[])
{
    char       **p;
    time_t     t;
    struct tm  tm;
    if (argc != 8) {
        fprintf(stderr, &quot;Usage: %s yyyy mm dd HH MM SS isdst\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    p = &amp;argv[1];
    tm.tm_year  = atoi(*p++) - 1900;
    tm.tm_mon   = atoi(*p++) - 1;
    tm.tm_mday  = atoi(*p++);
    tm.tm_hour  = atoi(*p++);
    tm.tm_min   = atoi(*p++);
    tm.tm_sec   = atoi(*p++);
    tm.tm_isdst = atoi(*p++);
    errno = 0;
    tm.tm_wday = -1;
    t = my_mktime(&amp;tm);
    if (tm.tm_wday == -1)
        err(EXIT_FAILURE, &quot;mktime&quot;);
    if (errno == EINVAL || errno == ENOTUNIQ)
        warn(&quot;my_mktime&quot;);
    if (is_signed(time_t))
        printf(&quot;%jd\n&quot;, (intmax_t) t);
    else
        printf(&quot;%ju\n&quot;, (uintmax_t) t);
    exit(EXIT_SUCCESS);
}
static time_t
my_mktime(struct tm *tp)
{
    int            e, isdst;
    time_t         t;
    struct tm      tm;
    unsigned char  wday[sizeof(tp-&gt;tm_wday)];
    e = errno;
    tm = *tp;
    isdst = tp-&gt;tm_isdst;
    memcpy(wday, &amp;tp-&gt;tm_wday, sizeof(wday));
    tp-&gt;tm_wday = -1;
    t = mktime(tp);
    if (tp-&gt;tm_wday == -1) {
        memcpy(&amp;tp-&gt;tm_wday, wday, sizeof(wday));
        return -1;
    }
    if (isdst == -1)
        tm.tm_isdst = tp-&gt;tm_isdst;
    if (   tm.tm_sec   != tp-&gt;tm_sec
        || tm.tm_min   != tp-&gt;tm_min
        || tm.tm_hour  != tp-&gt;tm_hour
        || tm.tm_mday  != tp-&gt;tm_mday
        || tm.tm_mon   != tp-&gt;tm_mon
        || tm.tm_year  != tp-&gt;tm_year
        || tm.tm_isdst != tp-&gt;tm_isdst)
    {
        errno = EINVAL;
        return t;
    }
    if (isdst != -1)
        goto out;
    tm = *tp;
    tm.tm_isdst = !tm.tm_isdst;
    tm.tm_wday = -1;
    mktime(&amp;tm);
    if (tm.tm_wday == -1)
        goto out;
    if (tm.tm_isdst != tp-&gt;tm_isdst) {
        errno = ENOTUNIQ;
        return t;
    }
out:
    errno = e;
    return t;
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), <b><a href="/docs/linux/man/3-clock/">clock</a></b>(3), <b><a href="/docs/linux/man/3-difftime/">difftime</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3), <b><a href="/docs/linux/man/3-timegm/">timegm</a></b>(3), <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
