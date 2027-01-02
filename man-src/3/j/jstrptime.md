---
title: "jstrptime(3)"
name: "jstrptime"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jstrptime/"
description: "jstrptime – convert a string representation of jalali date and time to a jalali time jtm structure"
---

<p>jstrptime – convert a string representation of jalali date and time to a jalali time jtm structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
char *jstrptime(const char *s, const char *format, struct jtm *jtm);</code></pre><p>Link with -ljalali</p><h2>DESCRIPTION</h2>
<p>The <b>jstrptime</b>() function is the converse function to <b>jstrftime</b>(3) and converts the character string pointed to by <i>s</i> to values which are stored in the <i>jtm</i> structure pointed to by <i>jtm</i>, using the format specified by <i>format</i>. Here <i>format</i> is a character string that consists of field descriptors and text characters, reminiscent of <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3). Each field descriptor consists of a <b>%</b> character followed by another character that specifies the replacement for the field descriptor. All other characters in the <i>format</i> string must have a matching character in the input string. There should be whitespace or other alphanumeric characters between any two field descriptors.</p>
<p>The <b>jstrptime</b>() function processes the input string from left to right. Each of the three possible input elements (whitespace, literal, or format) are handled one after the other. If the input cannot be matched to the format string the function stops. The remainder of the format and input strings are not processed.</p>
<p>The supported input field descriptors are listed below. In case a text string (such as a weekday or month name) is to be matched, the comparison is case insensitive. In case a number is to be matched, leading zeros are permitted but not required.</p>
<dl> 
<dt><b>%%</b></dt> 
<dd>The <b>%</b> character.</dd> 
<dt><b>%a</b> or <b>%A</b> or <b>%h</b> or <b>%q</b></dt> 
<dd>The weekday name in abbreviated form or the full name.</dd> 
<dt><b>%b</b> or <b>%B</b></dt> 
<dd>The month name in abbreviated form or the full name.</dd> 
<dt><b>%d</b> or <b>%e</b></dt> 
<dd>The day of month (1-31).</dd> 
<dt><b>%H</b></dt> 
<dd>The hour (0-23).</dd> 
<dt><b>%j</b></dt> 
<dd>The day number in the year (1-366).</dd> 
<dt><b>%m</b></dt> 
<dd>The month number (1-12).</dd> 
<dt><b>%M</b></dt> 
<dd>The minute (0-59).</dd> 
<dt><b>%s</b></dt> 
<dd>Seconds since UTC Epoch.</dd> 
<dt><b>%S</b></dt> 
<dd>The second (0-59).</dd> 
<dt><b>%y</b></dt> 
<dd>The year within century (0-99). When a century is not otherwise specified, values in the range 19-99 refer to years in the fourteenth century (1319-1399); values in the range 00-18 refer to years in the fifteenth century (1400-1418).</dd> 
<dt><b>%Y</b></dt> 
<dd>The year, including century (for example, 1390).</dd>
</dl>
<p>The broken-down jalali time structure <i>jtm</i> is defined in <i>&lt;jtime.h&gt;</i> as follows:</p>

<pre>struct jtm {
    int tm_sec;        /* seconds */
    int tm_min;        /* minutes */
    int tm_hour;       /* hours */
    int tm_mday;       /* day of the month */
    int tm_mon;        /* month */
    int tm_year;       /* year */
    int tm_wday;       /* day of the week */
    int tm_yday;       /* day in the year */
    int tm_isdst;      /* daylight saving time */
};</pre><h2>RETURN VALUE</h2>
<p>The return value of the function is a pointer to the first character not processed in this function call. In case the input string contains more characters than required by the format string the return value points right after the last consumed input character. In case the whole input string is consumed the return value points to the null byte at the end of the string. If <b>jstrptime</b>() fails to match all of the format string and therefore an error occurred the function returns NULL.</p> <h2>CONFORMING TO</h2>
<p>C99.</p> <h2>NOTES</h2>
<p>In principle, this function does not initialize <i>jtm</i> but only stores the values specified. This means that <i>jtm</i> should be initialized before the call. libjalali does not touch those fields which are not explicitly specified.</p>
 <h2>EXAMPLE</h2>
<p>The following example demonstrates the use of <b>jstrptime</b>(3) and <b>jstrftime</b>(3).</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;time.h&gt;
#include &lt;jalali.h&gt;
#include &lt;jtime.h&gt;
int
main(void)
{
    struct jtm tm;
    char buf[255];
    memset(&amp;jtm, 0, sizeof(struct jtm));
    jstrptime(&quot;1390-03-17 08:33:01&quot;, &quot;%Y-%m-%d %H:%M:%S&quot;, &amp;jtm);
    jstrftime(buf, sizeof(buf), &quot;%d %b %Y %H:%M&quot;, &amp;jtm);
    puts(buf);
    exit(EXIT_SUCCESS);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b>jdate</b>(1), <b>jcal</b>(1), <b><a href="/docs/linux/man/3-getdate/">getdate</a></b>(3), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3), <b>jstrftime</b>(3), <b>jctime</b>(3), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p> <h2>COLOPHON</h2>
<p>This page is part of release 0.2 of the libjalali <i>man-pages</i></p> <h2>AUTHOR</h2>
<p>Written by Ashkan Ghassemi. &lt;ghassemi@ftml.net&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report libjalali bugs to &lt;ghassemi@ftml.net&gt;</p>
<p>libjalali home page: &lt;http://savannah.nongnu.org/projects/jcal/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Ashkan Ghassemi.</p>
<p>License LGPLv3+: GNU LGPL version 3 or later &lt;http://gnu.org/licenses/lgpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
