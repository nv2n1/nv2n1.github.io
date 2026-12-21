---
title: "tm(3)"
name: "tm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tm/"
description: "tm – broken-down time"
---

<p>tm – broken-down time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
struct tm {
    int         tm_sec;    /* Seconds          [0, 60] */
    int         tm_min;    /* Minutes          [0, 59] */
    int         tm_hour;   /* Hour             [0, 23] */
    int         tm_mday;   /* Day of the month [1, 31] */
    int         tm_mon;    /* Month            [0, 11]  (January = 0) */
    int         tm_year;   /* Year minus 1900 */
    int         tm_wday;   /* Day of the week  [0, 6]   (Sunday = 0) */
    int         tm_yday;   /* Day of the year  [0, 365] (Jan/01 = 0) */
    int         tm_isdst;  /* Daylight savings flag */
    /* Since POSIX.1-2024:  */
    long        tm_gmtoff; /* Seconds East of UTC */
    const char *tm_zone;   /* Timezone abbreviation */
};</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>tm_gmtoff, tm_zone:</p><pre><code>    Since glibc 2.20:
        _DEFAULT_SOURCE
    glibc 2.20 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Describes time, broken down into distinct components.</p>
<p><i>tm_isdst</i> describes whether daylight saving time is in effect at the time described. The value is positive if daylight saving time is in effect, zero if it is not, and negative if the information is not available.</p>
<p><i>tm_gmtoff</i> is the difference, in seconds, of the timezone represented by this broken-down time and UTC (this is the additive inverse of <b><a href="/docs/linux/man/3-timezone/">timezone</a></b>(3)).</p>
<p><i>tm_zone</i> is the equivalent of <b><a href="/docs/linux/man/3-tzname/">tzname</a></b>(3) for the timezone represented by this broken-down time.</p> <h2>VERSIONS</h2>
<p>In C90, <i>tm_sec</i> could represent values in the range [<b>0</b>, <b>61</b>], which could represent a double leap second. UTC doesn't permit double leap seconds, so it was limited to <b>60</b> in C99.</p>
<p><b><a href="/docs/linux/man/3-timezone/">timezone</a></b>(3), as a variable, is an XSI extension: some systems provide the V7-compatible <b><a href="/docs/linux/man/3-timezone/">timezone</a></b>(3) function. The <i>tm_gmtoff</i> field provides an alternative (with the opposite sign) for those systems.</p>
<p><i>tm_zone</i> points to static storage and may be overridden on subsequent calls to <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3) and similar functions (however, this never happens under glibc).</p> <h2>STANDARDS</h2>
<p>C23, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-1988.</p>
<p><i>tm_gmtoff</i> and <i>tm_zone</i> originate from 4.3BSD-Tahoe (where <i>tm_zone</i> is a <i>char *</i>), and were first standardized in POSIX.1-2024.</p> <h2>NOTES</h2>
<p><i>tm_sec</i> can represent a leap second with the value <b>60</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
