---
title: "strptime(3)"
name: "strptime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strptime/"
description: "strptime – string parse time"
---

<p>strptime – string parse time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _XOPEN_SOURCE       /* See feature_test_macros(7) */
#include &lt;time.h&gt;
char *strptime(const char *restrict s, const char *restrict format,
               struct tm *restrict tm);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strptime</b>() function is the converse of <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3); it converts the character string pointed to by <i>s</i> to values which are stored in the &quot;broken-down time&quot; structure pointed to by <i>tm</i>, using the format specified by <i>format</i>.</p>
<p>The broken-down time structure <i>tm</i> is described in <b><a href="/docs/linux/man/3-tm/">tm</a></b>(3type).</p>
<p>The <i>format</i> argument is a character string that consists of field descriptors and text characters, reminiscent of <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3). Each field descriptor consists of a <b>%</b> character followed by another character that specifies the replacement for the field descriptor. All other characters in the <i>format</i> string must have a matching character in the input string, except for whitespace, which matches zero or more whitespace characters in the input string. There should be whitespace or other alphanumeric characters between any two field descriptors.</p>
<p>The <b>strptime</b>() function processes the input string from left to right. Each of the three possible input elements (whitespace, literal, or format) is handled one after the other. If the input cannot be matched to the format string, the function stops. The remainder of the format and input strings are not processed.</p>
<p>The supported input field descriptors are listed below. In case a text string (such as the name of a day of the week or a month name) is to be matched, the comparison is case insensitive. In case a number is to be matched, leading zeros are permitted but not required.</p>
<dl> 
<dt><b>%%</b></dt> 
<dd>The <b>%</b> character.</dd> 
<dt><b>%a</b> or <b>%A</b></dt> 
<dd>The name of the day of the week according to the current locale, in abbreviated form or the full name.</dd> 
<dt><b>%b</b> or <b>%B</b> or <b>%h</b></dt> 
<dd>The month name according to the current locale, in abbreviated form or the full name.</dd> 
<dt><b>%c</b></dt> 
<dd>The date and time representation for the current locale.</dd> 
<dt><b>%C</b></dt> 
<dd>The century number (0–99).</dd> 
<dt><b>%d</b> or <b>%e</b></dt> 
<dd>The day of month (1–31).</dd> 
<dt><b>%D</b></dt> 
<dd>Equivalent to <b>%m/%d/%y</b>. (This is the American style date, very confusing to non-Americans, especially since <b>%d/%m/%y</b> is widely used in Europe. The ISO 8601 standard format is <b>%Y-%m-%d</b>.)</dd> 
<dt><b>%H</b></dt> 
<dd>The hour (0–23).</dd> 
<dt><b>%I</b></dt> 
<dd>The hour on a 12-hour clock (1–12).</dd> 
<dt><b>%j</b></dt> 
<dd>The day number in the year (1–366).</dd> 
<dt><b>%m</b></dt> 
<dd>The month number (1–12).</dd> 
<dt><b>%M</b></dt> 
<dd>The minute (0–59).</dd> 
<dt><b>%n</b></dt> 
<dd>Arbitrary whitespace.</dd> 
<dt><b>%p</b></dt> 
<dd>The locale's equivalent of AM or PM. (Note: there may be none.)</dd> 
<dt><b>%r</b></dt> 
<dd>The 12-hour clock time (using the locale's AM or PM). In the POSIX locale equivalent to <b>%I:%M:%S %p</b>. If <i>t_fmt_ampm</i> is empty in the <b>LC_TIME</b> part of the current locale, then the behavior is undefined.</dd> 
<dt><b>%R</b></dt> 
<dd>Equivalent to <b>%H:%M</b>.</dd> 
<dt><b>%S</b></dt> 
<dd>The second (0–60; 60 may occur for leap seconds; earlier also 61 was allowed).</dd> 
<dt><b>%t</b></dt> 
<dd>Arbitrary whitespace.</dd> 
<dt><b>%T</b></dt> 
<dd>Equivalent to <b>%H:%M:%S</b>.</dd> 
<dt><b>%U</b></dt> 
<dd>The week number with Sunday the first day of the week (0–53). The first Sunday of January is the first day of week 1.</dd> 
<dt><b>%w</b></dt> 
<dd>The ordinal number of the day of the week (0–6), with Sunday = 0.</dd> 
<dt><b>%W</b></dt> 
<dd>The week number with Monday the first day of the week (0–53). The first Monday of January is the first day of week 1.</dd> 
<dt><b>%x</b></dt> 
<dd>The date, using the locale's date format.</dd> 
<dt><b>%X</b></dt> 
<dd>The time, using the locale's time format.</dd> 
<dt><b>%y</b></dt> 
<dd>The year within century (0–99). When a century is not otherwise specified, values in the range 69–99 refer to years in the twentieth century (1969–1999); values in the range 00–68 refer to years in the twenty-first century (2000–2068).</dd> 
<dt><b>%Y</b></dt> 
<dd>The year, including century (for example, 1991).</dd>
</dl>
<p>Some field descriptors can be modified by the E or O modifier characters to indicate that an alternative format or specification should be used. If the alternative format or specification does not exist in the current locale, the unmodified field descriptor is used.</p>
<p>The E modifier specifies that the input string may contain alternative locale-dependent versions of the date and time representation:</p>
<dl> 
<dt><b>%Ec</b></dt> 
<dd>The locale's alternative date and time representation.</dd> 
<dt><b>%EC</b></dt> 
<dd>The name of the base year (period) in the locale's alternative representation.</dd> 
<dt><b>%Ex</b></dt> 
<dd>The locale's alternative date representation.</dd> 
<dt><b>%EX</b></dt> 
<dd>The locale's alternative time representation.</dd> 
<dt><b>%Ey</b></dt> 
<dd>The offset from <b>%EC</b> (year only) in the locale's alternative representation.</dd> 
<dt><b>%EY</b></dt> 
<dd>The full alternative year representation.</dd>
</dl>
<p>The O modifier specifies that the numerical input may be in an alternative locale-dependent format:</p>
<dl> 
<dt><b>%Od</b> or <b>%Oe</b></dt> 
<dd>The day of the month using the locale's alternative numeric symbols; leading zeros are permitted but not required.</dd> 
<dt><b>%OH</b></dt> 
<dd>The hour (24-hour clock) using the locale's alternative numeric symbols.</dd> 
<dt><b>%OI</b></dt> 
<dd>The hour (12-hour clock) using the locale's alternative numeric symbols.</dd> 
<dt><b>%Om</b></dt> 
<dd>The month using the locale's alternative numeric symbols.</dd> 
<dt><b>%OM</b></dt> 
<dd>The minutes using the locale's alternative numeric symbols.</dd> 
<dt><b>%OS</b></dt> 
<dd>The seconds using the locale's alternative numeric symbols.</dd> 
<dt><b>%OU</b></dt> 
<dd>The week number of the year (Sunday as the first day of the week) using the locale's alternative numeric symbols.</dd> 
<dt><b>%Ow</b></dt> 
<dd>The ordinal number of the day of the week (Sunday=0), using the locale's alternative numeric symbols.</dd> 
<dt><b>%OW</b></dt> 
<dd>The week number of the year (Monday as the first day of the week) using the locale's alternative numeric symbols.</dd> 
<dt><b>%Oy</b></dt> 
<dd>The year (offset from <b>%C</b>) using the locale's alternative numeric symbols.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The return value of the function is a pointer to the first character not processed in this function call. In case the input string contains more characters than required by the format string, the return value points right after the last consumed input character. In case the whole input string is consumed, the return value points to the null byte at the end of the string. If <b>strptime</b>() fails to match all of the format string and therefore an error occurred, the function returns NULL.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strptime ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SUSv2.</p> <h2>NOTES</h2>
<p>In principle, this function does not initialize <i>tm</i> but stores only the values specified. This means that <i>tm</i> should be initialized before the call. Details differ a bit between different UNIX systems. The glibc implementation does not touch those fields which are not explicitly specified, except that it recomputes the <i>tm_wday</i> and <i>tm_yday</i> fields if any of the year, month, or day elements changed.</p>
<p>The 'y' (year in century) specification is taken to specify a year in the range 1950–2049 by glibc 2.0. It is taken to be a year in 1969–2068 since glibc 2.1.</p> <h3>glibc notes</h3>
<p>For reasons of symmetry, glibc tries to support for <b>strptime</b>() the same format characters as for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). (In most cases, the corresponding fields are parsed, but no field in <i>tm</i> is changed.) This leads to:</p>
<dl> 
<dt><b>%F</b></dt> 
<dd>Equivalent to <b>%Y-%m-%d</b>, the ISO 8601 date format.</dd> 
<dt><b>%g</b></dt> 
<dd>The year corresponding to the ISO week number, but without the century (0–99).</dd> 
<dt><b>%G</b></dt> 
<dd>The year corresponding to the ISO week number. (For example, 1991.)</dd> 
<dt><b>%u</b></dt> 
<dd>The day of the week as a decimal number (1–7, where Monday = 1).</dd> 
<dt><b>%V</b></dt> 
<dd>The ISO 8601:1988 week number as a decimal number (1–53). If the week (starting on Monday) containing 1 January has four or more days in the new year, then it is considered week 1. Otherwise, it is the last week of the previous year, and the next week is week 1.</dd> 
<dt><b>%z</b></dt> 
<dd>An RFC-822/ISO 8601 standard timezone specification.</dd> 
<dt><b>%Z</b></dt> 
<dd>The timezone name.</dd>
</dl>
<p>Similarly, because of GNU extensions to <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b>%k</b> is accepted as a synonym for <b>%H</b>, and <b>%l</b> should be accepted as a synonym for <b>%I</b>, and <b>%P</b> is accepted as a synonym for <b>%p</b>. Finally:</p>
<dl> 
<dt><b>%s</b></dt> 
<dd>The number of seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC). Leap seconds are not counted unless leap second support is available.</dd>
</dl>
<p>The glibc implementation does not require whitespace between two field descriptors.</p> <h2>EXAMPLES</h2>
<p>The following example demonstrates the use of <b>strptime</b>() and <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3).</p>

<pre>#define _XOPEN_SOURCE
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;time.h&gt;
int
main(void)
{
    struct tm tm;
    char buf[255];
    memset(&amp;tm, 0, sizeof(tm));
    strptime(&quot;2001-11-12 18:31:01&quot;, &quot;%Y-%m-%d %H:%M:%S&quot;, &amp;tm);
    strftime(buf, sizeof(buf), &quot;%d %b %Y %H:%M&quot;, &amp;tm);
    puts(buf);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-getdate/">getdate</a></b>(3), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</p>
