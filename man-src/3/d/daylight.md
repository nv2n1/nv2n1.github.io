---

title: "daylight(3)"
name: "daylight"
section: "3"
letter: "d"
url: "/docs/linux/man/3-daylight/"
description: "tzset, tzname, timezone, daylight – initialize time conversion information"
---

<p>tzset, tzname, timezone, daylight – initialize time conversion information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
void tzset(void);
extern char *tzname[2];
extern long timezone;
extern int daylight;</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>tzset():</p><pre><code>    _POSIX_C_SOURCE</code></pre><p>tzname:</p><pre><code>    _POSIX_C_SOURCE</code></pre><p>timezone, daylight:</p><pre><code>    _XOPEN_SOURCE
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tzset</b>() function initializes the <i>tzname</i> variable from the <b>TZ</b> environment variable. This function is automatically called by the other time conversion functions that depend on the timezone. In a System-V-like environment, it will also set the variables <i>timezone</i> (seconds West of UTC) and <i>daylight</i> (to 0 if this timezone does not have any daylight saving time rules, or to nonzero if there is a time, past, present, or future when daylight saving time applies).</p>
<p>The <b>tzset</b>() function initializes these variables to unspecified values if this timezone is a geographical timezone like &quot;America/New_York&quot; (see below).</p>
<p>If the <b>TZ</b> variable does not appear in the environment, the system timezone is used. The system timezone is configured by copying, or linking, a file in the <b><a href="/docs/linux/man/5-tzfile/">tzfile</a></b>(5) format to <i>/etc/localtime</i>. A timezone database of these files may be located in the system timezone directory (see the <b>FILES</b> section below).</p>
<p>If the <b>TZ</b> variable does appear in the environment, but its value is empty, or its value cannot be interpreted using any of the formats specified below, then Coordinated Universal Time (UTC) is used.</p>
<p>A nonempty value of <b>TZ</b> can be one of two formats, either of which can be preceded by a colon which is ignored. The first format is a string of characters that directly represent the timezone to be used:</p>

<pre><i>std offset</i>[<i>dst</i>[<i>offset</i>][,<i>start</i>[<i>/time</i>],<i>end</i>[<i>/time</i>]]]
</pre><p>There are no spaces in the specification. The <i>std</i> string specifies an abbreviation for the timezone and must be three or more alphabetic characters. When enclosed between the less-than (&lt;) and greater-than (&gt;) signs, the character set is expanded to include the plus (+) sign, the minus (-) sign, and digits. The <i>offset</i> string immediately follows <i>std</i> and specifies the time value to be added to the local time to get Coordinated Universal Time (UTC). The <i>offset</i> is positive if the local timezone is west of the Prime Meridian and negative if it is east. The hour must be between 0 and 24, and the minutes and seconds 00 and 59:</p>

<pre>[<i>+</i>|<i>-</i>]<i>hh</i>[<i>:mm</i>[<i>:ss</i>]]
</pre><p>The <i>dst</i> string and <i>offset</i> specify the name and offset for the corresponding daylight saving timezone. If the offset is omitted, it defaults to one hour ahead of standard time.</p>
<p>The <i>start</i> field specifies when daylight saving time goes into effect and the <i>end</i> field specifies when the change is made back to standard time. These fields may have the following formats:</p>
<dl> 
<dt>J<i>n</i></dt> 
<dd>This specifies the Julian day with <i>n</i> between 1 and 365. Leap days are not counted. In this format, February 29 can't be represented; February 28 is day 59, and March 1 is always day 60.</dd> 
<dt><i>n</i></dt> 
<dd>This specifies the zero-based Julian day with <i>n</i> between 0 and 365. February 29 is counted in leap years.</dd> 
<dt>M<i>m</i>.<i>w</i>.<i>d</i></dt> 
<dd>This specifies day <i>d</i> (0 &lt;= <i>d</i> &lt;= 6) of week <i>w</i> (1 &lt;= <i>w</i> &lt;= 5) of month <i>m</i> (1 &lt;= <i>m</i> &lt;= 12). Week 1 is the first week in which day <i>d</i> occurs and week 5 is the last week in which day <i>d</i> occurs. Day 0 is a Sunday.</dd>
</dl>
<p>The <i>time</i> fields specify when, in the local time currently in effect, the change to the other time occurs. They use the same format as <i>offset</i> except that the hour can be in the range [<b>-167</b>,  <b>167</b>] to represent times before and after the named day. If omitted, the default is 02:00:00.</p>
<p>Here is an example for New Zealand, where the standard time (NZST) is 12 hours ahead of UTC, and daylight saving time (NZDT), 13 hours ahead of UTC, runs from September's last Sunday, at the default time 02:00:00, to April's first Sunday at 03:00:00.</p>

<pre>TZ=&quot;NZST-12:00:00NZDT-13:00:00,M9.5.0,M4.1.0/3&quot;
</pre><p>The second —or &quot;geographical&quot;— format specifies that the timezone information should be read from a file:</p>

<pre>filespec
</pre><p>The <i>filespec</i> specifies a <b><a href="/docs/linux/man/5-tzfile/">tzfile</a></b>(5)-format file to read the timezone information from. If <i>filespec</i> does not begin with a '<b>/</b>', the file specification is relative to the system timezone directory. If the specified file cannot be read or interpreted, Coordinated Universal Time (UTC) is used; however, applications should not depend on random <i>filespec</i> values standing for UTC, as <b>TZ</b> formats may be extended in the future.</p>
<p>Here's an example, once more for New Zealand:</p>

<pre>TZ=&quot;Pacific/Auckland&quot;
</pre><h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TZ</b></dt> 
<dd>If this variable is set its value takes precedence over the system configured timezone.</dd> 
<dt><b>TZDIR</b></dt> 
<dd>If this variable is set its value takes precedence over the system configured timezone database directory path.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/localtime</i></dt> 
<dd>The system timezone file.</dd> 
<dt><i>/usr/share/zoneinfo/</i></dt> 
<dd>The system timezone database directory.</dd> 
<dt><i>/usr/share/zoneinfo/posixrules</i></dt> 
<dd>When a TZ string includes a dst timezone without anything following it, then this file is used for the start/end rules. It is in the <b><a href="/docs/linux/man/5-tzfile/">tzfile</a></b>(5) format. By default, the zoneinfo Makefile hard links it to the <i>America/New_York</i> tzfile.</dd>
</dl>
<p>Above are the current standard file locations, but they are configurable when glibc is compiled.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tzset ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>tzset</b>()</dt> 
 
<dt><i>tzname</i></dt> 
<dd>POSIX.1-1988, SVr4, 4.3BSD.</dd> 
<dt><i>timezone</i></dt> 
 
<dt><i>daylight</i></dt> 
<dd>POSIX.1-2001 (XSI), SVr4, 4.3BSD.</dd>
</dl>
<p>4.3BSD had a function <b>char *timezone(</b><i>zone</i><b>, </b><i>dst</i><b>)</b> that returned the name of the timezone corresponding to its first argument (minutes West of UTC). If the second argument was 0, the standard name was used, otherwise the daylight saving time version.</p> <h2>CAVEATS</h2>
<p>Because the values of <i>tzname</i>, <i>timezone</i>, and <i>daylight</i> are often unspecified, and accessing them can lead to undefined behavior in multithreaded applications, code should instead obtain time zone offset and abbreviations from the <i>tm_gmtoff</i> and <i>tm_zone</i> members of the broken-down time structure <b><a href="/docs/linux/man/3-tm/">tm</a></b>(3type).</p> <h2>BUGS</h2>
<p>Since this function does not report errors, there's no way to know if the value of TZ represents a valid time zone.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), <b><a href="/docs/linux/man/5-tzfile/">tzfile</a></b>(5)</p>
