---

title: "getdate_err(3)"
name: "getdate_err"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdate_err/"
description: "getdate, getdate_r – convert a date-plus-time string to broken-down time"
---

<p>getdate, getdate_r – convert a date-plus-time string to broken-down time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
struct tm *getdate(const char *string);
extern int getdate_err;
int getdate_r(const char *restrict string, struct tm *restrict res);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getdate():</p><pre><code>    _XOPEN_SOURCE &gt;= 500</code></pre><p>getdate_r():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>getdate</b>() converts a string representation of a date and time, contained in the buffer pointed to by <i>string</i>, into a broken-down time. The broken-down time is stored in a <i>tm</i> structure, and a pointer to this structure is returned as the function result. This <i>tm</i> structure is allocated in static storage, and consequently it will be overwritten by further calls to <b>getdate</b>().</p>
<p>In contrast to <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3), (which has a <i>format</i> argument), <b>getdate</b>() uses the formats found in the file whose full pathname is given in the environment variable <b>DATEMSK</b>. The first line in the file that matches the given input string is used for the conversion.</p>
<p>The matching is done case insensitively. Superfluous whitespace, either in the pattern or in the string to be converted, is ignored.</p>
<p>The conversion specifications that a pattern can contain are those given for <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3). One more conversion specification is specified in POSIX.1-2001:</p>
<dl> 
<dt><b>%Z</b></dt> 
<dd>Timezone name. This is not implemented in glibc.</dd>
</dl>
<p>When <b>%Z</b> is given, the structure containing the broken-down time is initialized with values corresponding to the current time in the given timezone. Otherwise, the structure is initialized to the broken-down time corresponding to the current local time (as by a call to <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3)).</p>
<p>When only the day of the week is given, the day is taken to be the first such day on or after today.</p>
<p>When only the month is given (and no year), the month is taken to be the first such month equal to or after the current month. If no day is given, it is the first day of the month.</p>
<p>When no hour, minute, and second are given, the current hour, minute, and second are taken.</p>
<p>If no date is given, but we know the hour, then that hour is taken to be the first such hour equal to or after the current hour.</p>
<p><b>getdate_r</b>() is a GNU extension that provides a reentrant version of <b>getdate</b>(). Rather than using a global variable to report errors and a static buffer to return the broken down time, it returns errors via the function result value, and returns the resulting broken-down time in the caller-allocated buffer pointed to by the argument <i>res</i>.</p> <h2>RETURN VALUE</h2>
<p>When successful, <b>getdate</b>() returns a pointer to a <i>struct tm</i>. Otherwise, it returns NULL and sets the global variable <i>getdate_err</i> to one of the error numbers shown below. Changes to <i>errno</i> are unspecified.</p>
<p>On success <b>getdate_r</b>() returns 0; on error it returns one of the error numbers shown below.</p> <h2>ERRORS</h2>
<p>The following errors are returned via <i>getdate_err</i> (for <b>getdate</b>()) or as the function result (for <b>getdate_r</b>()):</p>
<dl> 
<dt><b>1</b></dt> 
<dd>The <b>DATEMSK</b> environment variable is not defined, or its value is an empty string.</dd> 
<dt><b>2</b></dt> 
<dd>The template file specified by <b>DATEMSK</b> cannot be opened for reading.</dd> 
<dt><b>3</b></dt> 
<dd>Failed to get file status information.</dd> 
<dt><b>4</b></dt> 
<dd>The template file is not a regular file.</dd> 
<dt><b>5</b></dt> 
<dd>An error was encountered while reading the template file.</dd> 
<dt><b>6</b></dt> 
<dd>Memory allocation failed (not enough memory available).</dd> 
<dt><b>7</b></dt> 
<dd>There is no line in the file that matches the input.</dd> 
<dt><b>8</b></dt> 
<dd>Invalid input specification.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DATEMSK</b></dt> 
<dd>File containing format patterns.</dd> 
<dt><b>TZ</b></dt> 
 
<dt><b>LC_TIME</b></dt> 
<dd>Variables used by <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getdate ()</td> <td>Thread safety</td> <td>MT-Unsafe race:getdate env locale</td> </tr> <tr> <td>getdate_r ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The POSIX.1 specification for <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3) contains conversion specifications using the <b>%E</b> or <b>%O</b> modifier, while such specifications are not given for <b>getdate</b>(). In glibc, <b>getdate</b>() is implemented using <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3), so that precisely the same conversions are supported by both.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>The program below calls <b>getdate</b>() for each of its command-line arguments, and for each call displays the values in the fields of the returned <i>tm</i> structure. The following shell session demonstrates the operation of the program:</p>

<pre>$<b> TFILE=$PWD/tfile</b>
$<b> echo '%A' &gt; $TFILE </b>      # Full name of the day of the week
$<b> echo '%T' &gt;&gt; $TFILE</b>      # Time (HH:MM:SS)
$<b> echo '%F' &gt;&gt; $TFILE</b>      # ISO date (YYYY-MM-DD)
$<b> date</b>
$<b> export DATEMSK=$TFILE</b>
$<b> ./a.out Tuesday '2009-12-28' '12:22:33'</b>
Sun Sep  7 06:03:36 CEST 2008
Call 1 (&quot;Tuesday&quot;) succeeded:
    tm_sec   = 36
    tm_min   = 3
    tm_hour  = 6
    tm_mday  = 9
    tm_mon   = 8
    tm_year  = 108
    tm_wday  = 2
    tm_yday  = 252
    tm_isdst = 1
Call 2 (&quot;2009-12-28&quot;) succeeded:
    tm_sec   = 36
    tm_min   = 3
    tm_hour  = 6
    tm_mday  = 28
    tm_mon   = 11
    tm_year  = 109
    tm_wday  = 1
    tm_yday  = 361
    tm_isdst = 0
Call 3 (&quot;12:22:33&quot;) succeeded:
    tm_sec   = 33
    tm_min   = 22
    tm_hour  = 12
    tm_mday  = 7
    tm_mon   = 8
    tm_year  = 108
    tm_wday  = 0
    tm_yday  = 250
    tm_isdst = 1
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;time.h&gt;
int
main(int argc, char *argv[])
{
    struct tm *tmp;
    for (size_t j = 1; j &lt; argc; j++) {
        tmp = getdate(argv[j]);
        if (tmp == NULL) {
            printf(&quot;Call %zu failed; getdate_err = %d\n&quot;,
                   j, getdate_err);
            continue;
        }
        printf(&quot;Call %zu (\&quot;%s\&quot;) succeeded:\n&quot;, j, argv[j]);
        printf(&quot;    tm_sec   = %d\n&quot;, tmp-&gt;tm_sec);
        printf(&quot;    tm_min   = %d\n&quot;, tmp-&gt;tm_min);
        printf(&quot;    tm_hour  = %d\n&quot;, tmp-&gt;tm_hour);
        printf(&quot;    tm_mday  = %d\n&quot;, tmp-&gt;tm_mday);
        printf(&quot;    tm_mon   = %d\n&quot;, tmp-&gt;tm_mon);
        printf(&quot;    tm_year  = %d\n&quot;, tmp-&gt;tm_year);
        printf(&quot;    tm_wday  = %d\n&quot;, tmp-&gt;tm_wday);
        printf(&quot;    tm_yday  = %d\n&quot;, tmp-&gt;tm_yday);
        printf(&quot;    tm_isdst = %d\n&quot;, tmp-&gt;tm_isdst);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3)</p>
