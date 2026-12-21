---
title: "time(3)"
name: "time"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time/"
description: "time – get time"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>time – get time</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
time_t time(time_t *tloc);</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>time</i>() function shall return the value of time in seconds since the Epoch.</p>
<p>The <i>tloc</i> argument points to an area where the return value is also stored. If <i>tloc</i> is a null pointer, no value is stored.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>time</i>() shall return the value of time. Otherwise, (<b>time_t</b>)-1 shall be returned.</p> <h2>ERRORS</h2>
<p>The <i>time</i>() function may fail if:</p>
<dl> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The number of seconds since the Epoch will not fit in an object of type <b>time_t</b>.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Getting the Current Time</h3>
<p>The following example uses the <i>time</i>() function to calculate the time elapsed, in seconds, since the Epoch, <i>localtime</i>() to convert that value to a broken-down time, and <i>asctime</i>() to convert the broken-down time values into a printable string.</p>
 <pre>#include &lt;stdio.h&gt;
#include &lt;time.h&gt;</pre>
<pre>int main(void)
{
time_t result;</pre>
<pre>    result = time(NULL);
    printf(&quot;%s%ju secs since the Epoch\n&quot;,
        asctime(localtime(&amp;result)),
            (uintmax_t)result);
    return(0);
}</pre> <p>This example writes the current time to <i>stdout</i> in a form like this:</p>
 <pre>Wed Jun 26 10:32:15 1996
835810335 secs since the Epoch</pre> <h3>Timing an Event</h3>
<p>The following example gets the current time, prints it out in the user's format, and prints the number of minutes to an event being timed.</p>
 <pre>#include &lt;time.h&gt;
#include &lt;stdio.h&gt;
...
time_t now;
int minutes_to_event;
...
time(&amp;now);
minutes_to_event = ...;
printf(&quot;The time is &quot;);
puts(asctime(localtime(&amp;now)));
printf(&quot;There are %d minutes to the event.\n&quot;,
    minutes_to_event);
...</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>time</i>() function returns a value in seconds while <i>clock_gettime</i>() and <i>gettimeofday</i>() return a <b>struct timespec</b> (seconds and nanoseconds) and <b>struct timeval</b> (seconds and microseconds), respectively, and are therefore capable of returning more precise times. The <i>times</i>() function is also capable of more precision than <i>time</i>() as it returns a value in clock ticks, although it returns the elapsed time since an arbitrary point such as system boot time, not since the epoch.</p>
<p>Implementations in which <b>time_t</b> is a 32-bit signed integer (many historical implementations) fail in the year 2038. POSIX.1‐2008 does not address this problem. However, the use of the <b>time_t</b> type is mandated in order to ease the eventual fix.</p>
<p>On some systems the <i>time</i>() function is implemented using a system call that does not return an error condition in addition to the return value. On these systems it is impossible to differentiate between valid and invalid return values and hence overflow conditions cannot be reliably detected.</p>
<p>The use of the <i>&lt;time.h&gt;</i> header instead of <i>&lt;sys/types.h&gt;</i> allows compatibility with the ISO C standard.</p>
<p>Many historical implementations (including Version 7) and the 1984 /usr/group standard use <b>long</b> instead of <b>time_t</b>. This volume of POSIX.1‐2017 uses the latter type in order to agree with the ISO C standard.</p> <h2>FUTURE DIRECTIONS</h2>
<p>In a future version of this volume of POSIX.1‐2017, <b>time_t</b> is likely to be required to be capable of representing times far in the future. Whether this will be mandated as a 64-bit type or a requirement that a specific date in the future be representable (for example, 10000 AD) is not yet determined. Systems purchased after the approval of this volume of POSIX.1‐2017 should be evaluated to determine whether their lifetime will extend past 2038.</p> <h2>SEE ALSO</h2>
<p><i><i>asctime</i>()</i>, <i><i>clock</i>()</i>, <i><i>clock_getres</i>()</i>, <i><i>ctime</i>()</i>, <i><i>difftime</i>()</i>, <i><i>futimens</i>()</i>, <i><i>gettimeofday</i>()</i>, <i><i>gmtime</i>()</i>, <i><i>localtime</i>()</i>, <i><i>mktime</i>()</i>, <i><i>strftime</i>()</i>, <i><i>strptime</i>()</i>, <i><i>times</i>()</i>, <i><i>utime</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;time.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
