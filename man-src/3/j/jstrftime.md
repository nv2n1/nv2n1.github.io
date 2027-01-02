---
title: "jstrftime(3)"
name: "jstrftime"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jstrftime/"
description: "jstrftime – format jalali date and time"
---

<p>jstrftime – format jalali date and time</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;jtime.h&gt;
size_t jstrftime(char *s, size_t max, const char *format,
                const struct tm *jtm);</code></pre><p>Link with -ljalali</p><h2>DESCRIPTION</h2>
<p>The <b>jstrftime</b>() function formats the broken-down jalali time <i>jtm</i> according to the format specification <i>format</i> and places the result in the character array <i>s</i> of size <i>max</i>.</p>
<p>The format specification is a null-terminated string and may contain special character sequences called <i>conversion specifications</i>, each of which is introduced by a '%' character and terminated by some other character known as a <i>conversion specifier character</i>. All other character sequences are <i>ordinary character sequences</i>.</p>
<p>The characters of ordinary character sequences (including the null byte) are copied verbatim from <i>format</i> to <i>s</i>. However, the characters of conversion specifications are replaced as follows:</p>
<dl> 
<dt><b>%a</b></dt> 
<dd>The abbreviated weekday name.</dd> 
<dt><b>%A</b></dt> 
<dd>The full weekday name.</dd> 
<dt><b>%b</b></dt> 
<dd>The abbreviated month name.</dd> 
<dt><b>%B</b></dt> 
<dd>The full month name.</dd> 
<dt><b>%c</b></dt> 
<dd>The preferred date and time representation.</dd> 
<dt><b>%C</b></dt> 
<dd>The century number (year/100) as a 2-digit integer.</dd> 
<dt><b>%d</b></dt> 
<dd>The day of the month as a decimal number (range 01 to 31).</dd> 
<dt><b>%D</b></dt> 
<dd>Equivalent to <b>%Y/%m/%d</b>.</dd> 
<dt><b>%e</b></dt> 
<dd>Like <b>%d</b> The day of the month as a decimal number, but a leading zero is replaced by a space. (SU)</dd> 
<dt><b>%E</b></dt> 
<dd>The preferred date and time in Farsi. (utf8)</dd> 
<dt><b>%F</b></dt> 
<dd>Equivalent to <b>%Y-%m-%d</b> (similar to the ISO 8601 date format). (C99)</dd> 
<dt><b>%h</b></dt> 
<dd>The abbreviated Farsi transliterated weekday name.</dd> 
<dt><b>%q</b></dt> 
<dd>The full Farsi transliterated weekday name.</dd> 
<dt><b>%g</b></dt> 
<dd>The abbreviated Farsi weekday name. (utf8)</dd> 
<dt><b>%G</b></dt> 
<dd>The full Farsi weekday name. (utf8)</dd> 
<dt><b>%v</b></dt> 
<dd>The abbreviated Farsi month name. (utf8)</dd> 
<dt><b>%V</b></dt> 
<dd>The full Farsi month name. (utf8)</dd> 
<dt><b>%H</b></dt> 
<dd>The hour as a decimal number using a 24-hour clock (range 00 to 23).</dd> 
<dt><b>%I</b></dt> 
<dd>The hour as a decimal number using a 12-hour clock (range 01 to 12).</dd> 
<dt><b>%j</b></dt> 
<dd>The day of the year as a decimal number (range 001 to 366).</dd> 
<dt><b>%k</b></dt> 
<dd>The hour (24-hour clock) as a decimal number (range 0 to 23); single digits are preceded by a blank. (See also <b>%H</b>.) (TZ)</dd> 
<dt><b>%l</b></dt> 
<dd>The hour (12-hour clock) as a decimal number (range 1 to 12); single digits are preceded by a blank. (See also <b>%I</b>.) (TZ)</dd> 
<dt><b>%m</b></dt> 
<dd>The month as a decimal number (range 01 to 12).</dd> 
<dt><b>%M</b></dt> 
<dd>The minute as a decimal number (range 00 to 59).</dd> 
<dt><b>%n</b></dt> 
<dd>A newline character. (SU)</dd> 
<dt><b>%O</b></dt> 
<dd>AM or PM notation for the given time in Farsi equivalent. (utf8)</dd> 
<dt><b>%p</b></dt> 
<dd>Either &quot;AM&quot; or &quot;PM&quot; according to the given time value. Noon is treated as &quot;PM&quot; and midnight as &quot;AM&quot;.</dd> 
<dt><b>%P</b></dt> 
<dd>Like <b>%p</b> but in lowercase: &quot;am&quot; or &quot;pm&quot;</dd> 
<dt><b>%r</b></dt> 
<dd>The time in a.m. or p.m. notation. In the POSIX locale this is equivalent to <b>%I:%M:%S %p</b>. (SU)</dd> 
<dt><b>%R</b></dt> 
<dd>The time in 24-hour notation (<b>%H:%M</b>). (SU) For a version including the seconds, see <b>%T</b> below.</dd> 
<dt><b>%s</b></dt> 
<dd>The number of seconds since the Epoch, 1970-01-01 (1348-10-11) 00:00:00 +0000 (UTC). (TZ)</dd> 
<dt><b>%S</b></dt> 
<dd>The second as a decimal number (range 00 to 59).</dd> 
<dt><b>%t</b></dt> 
<dd>A tab character. (SU)</dd> 
<dt><b>%T</b></dt> 
<dd>The time in 24-hour notation (<b>%H:%M:%S</b>). (SU)</dd> 
<dt><b>%u</b></dt> 
<dd>The day of the week as a decimal, range 1 to 7, Saturday being 1. See also <b>%w</b>. (SU)</dd> 
<dt><b>%U</b></dt> 
<dd>The week number of the current year as a decimal number, range 00 to 53, starting with the first Sunday as the first day of week 01.</dd> 
<dt><b>%w</b></dt> 
<dd>The day of the week as a decimal, range 0 to 6, Saturday being 0. See also <b>%u</b>.</dd> 
<dt><b>%W</b></dt> 
<dd>The preferred date in %Y/%m/%d format and Farsi. (utf8)</dd> 
<dt><b>%x</b></dt> 
<dd>The preferred date representation without the time.</dd> 
<dt><b>%X</b></dt> 
<dd>The preferred time representation without the date in Farsi. (utf8)</dd> 
<dt><b>%y</b></dt> 
<dd>The year as a decimal number without a century (range 00 to 99).</dd> 
<dt><b>%Y</b></dt> 
<dd>The year as a decimal number including the century.</dd> 
<dt><b>%z</b></dt> 
<dd>The <i>+hhmm</i> or <i>-hhmm</i> numeric timezone (that is, the hour and minute offset from UTC). (SU)</dd> 
<dt><b>%Z</b></dt> 
<dd>The timezone or name or abbreviation.</dd> 
<dt><b>%%</b></dt> 
<dd>A literal '%' character.</dd>
</dl>
<p>The broken-down time structure <i>tm</i> is defined in <i>&lt;jtime.h&gt;</i>. See also <b>jctime</b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>jstrftime</b>() function returns the number of characters placed in the array <i>s</i>, not including the terminating null byte, provided the string, including the terminating null byte, fits. Otherwise, it returns max, and the contents of the array is undefined.</p> <h2>ENVIRONMENT</h2>
<p>The environment variables <b>TZ</b> and <b>LC_TIME</b> are used.</p> <h2>CONFORMING TO</h2>
<p>C99.</p> <h2>EXAMPLES</h2>
<p><b>RFC 2822-compliant date format</b> (with an English locale for %a and %b)</p>
<p> <br/> &quot;%a, %d %b %Y %T %z&quot;</p>
<p><b>RFC 822-compliant date format</b> (with an English locale for %a and %b)</p>
<p> <br/> &quot;%a, %d %b %y %T %z&quot;</p> <h3>Example Program</h3>
<p>The program below can be used to experiment with <b>jstrftime</b>().</p>
<p>Some examples of the result string produced by the libjalali implementation of <b>jstrftime</b>() are as follows: <br/>
</p>
<pre>$<b> ./a.out '%m'</b>
Result string is &quot;11&quot;</pre><p>Here's the program source:</p>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;time.h&gt;
#include &lt;jalali.h&gt;
#include &lt;jtime.h&gt;
int
main(int argc, char *argv[])
{
    char outstr[200];
    time_t t;
    struct tm *tmp;
    t = time(NULL);
    tmp = jlocaltime(&amp;t);
    if (tmp == NULL) {
        perror(&quot;jlocaltime&quot;);
        exit(EXIT_FAILURE);
    }
    if (jstrftime(outstr, sizeof(outstr), argv[1], tmp) == 0) {
        fprintf(stderr, &quot;jstrftime returned 0&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Result string is \&quot;%s\&quot;\n&quot;, outstr);
    exit(EXIT_SUCCESS);
}</pre> <h2>SEE ALSO</h2>
<p><b>jdate</b>(1), <b>jcal</b>(1), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b>jctime</b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3), <b>jstrptime</b>(3)</p> <h2>COLOPHON</h2>
<p>This page is part of release 0.2 of the libjalali <i>man-pages</i></p> <h2>AUTHOR</h2>
<p>Written by Ashkan Ghassemi. &lt;ghassemi@ftml.net&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report libjalali bugs to &lt;ghassemi@ftml.net&gt;</p>
<p>libjalali home page: &lt;http://savannah.nongnu.org/projects/jcal/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Ashkan Ghassemi.</p>
<p>License LGPLv3+: GNU LGPL version 3 or later &lt;http://gnu.org/licenses/lgpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
