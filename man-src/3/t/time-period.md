---
title: "Time::Period(3)"
name: "time-period"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-period/"
description: "Time::Period – A Perl module to deal with time periods."
---

<p>Time::Period – A Perl module to deal with time periods.</p> <h2>SYNOPSIS</h2>
<p>"use Time::Period;"</p><p>"$result = inPeriod($time, $period);"</p><h2>DESCRIPTION</h2>
<p>The <b>inPeriod</b> function determines if a given time falls within a given period. <b>inPeriod</b> returns <b>1</b> if the time does fall within the given period, <b>0</b> if not, and <b>-1</b> if <b>inPeriod</b> detects a malformed time or period.</p>
<p>The time is specified as per the &quot;time()&quot; function, which is assumed to be the number of non-leap seconds since January 1, 1970.</p>
<p>The period is specified as a string which adheres to the format</p>

<pre>        sub-period[, sub-period...]
</pre>
<p>or the string &quot;none&quot; or whitespace. The string &quot;none&quot; is not case sensitive.</p>
<p>If the period is blank, then any time period is assumed because the time period has not been restricted. In that case, <b>inPeriod</b> returns 1. If the period is &quot;none&quot;, then no time period applies and <b>inPeriod</b> returns 0.</p>
<p>A sub-period is of the form</p>

<pre>        scale {range [range ...]} [scale {range [range ...]}]
</pre>
<p>Scale must be one of nine different scales (or their equivalent codes):</p>

<pre>        Scale  | Scale | Valid Range Values
               | Code  |
        *******|*******|************************************************
        year   |  yr   | n     where n is an integer 0&lt;=n&lt;=99 or n&gt;=1970
        month  |  mo   | 1-12  or  jan, feb, mar, apr, may, jun, jul,
               |       |           aug, sep, oct, nov, dec
        week   |  wk   | 1-6
        yday   |  yd   | 1-366
        mday   |  md   | 1-31
        wday   |  wd   | 1-7   or  su, mo, tu, we, th, fr, sa
        hour   |  hr   | 0-23  or  12am 1am-11am 12noon 12pm 1pm-11pm
        minute |  min  | 0-59
        second |  sec  | 0-59
</pre>
<p>The same scale type may be specified multiple times. Additional scales simply extend the range defined by previous scales of the same type.</p>
<p>The range for a given scale must be a valid value in the form of</p>

<pre>        v
</pre>
<p>or</p>

<pre>        v-v
</pre>
<p>For the range specification v-v, if the first value is larger than the second value (e.g. &quot;min {20-10}&quot;), the range wraps around unless the scale specification is year.</p>
<p>Year does not wrap because the year is never really reset, it just increments. Ignoring that fact has lead to the dreaded year 2000 nightmare. When the year rolls over from 99 to 00, it has really rolled over a century, not gone back a century. <b>inPeriod</b> supports the dangerous two digit year notation because it is so rampant. However, <b>inPeriod</b> converts the two digit notation to four digits by prepending the first two digits from the current year. In the case of 99-1972, the 99 is translated to whatever current century it is (probably 20th), and then range 99-1972 is treated as 1972-1999. If it were the 21st century, then the range would be 1972-2099.</p>
<p>Anyway, if v-v is 9-2 and the scale is month, September, October, November, December, January, and February are the months that the range specifies. If v-v is 2-9, then the valid months are February, March, April, May, Jun, July, August, and September. 9-2 is the same as Sep-Feb.</p>
<p>v isn't a point in time. In the context of the hour scale, 9 specifies the time period from 9:00:00 am to 9:59:59 am. This is what most people would call 9-10. In other words, v is discrete in its time scale. 9 changes to 10 when 9:59:59 changes to 10:00:00, but it is 9 from 9:00:00 to 9:59:59. Just before 9:00:00, v was 8.</p>
<p>Note that whitespace can be anywhere and case is not important. Note also that scales must be specified either in long form (year, month, week, etc.) or in code form (yr, mo, wk, etc.). Scale forms may be mixed in a period statement.</p>
<p>Furthermore, when using letters to specify ranges, only the first two for week days or the first three for months are significant. January is a valid specification for jan, and Sunday is a valid specification for su. Sun is also valid for su.</p> <h3>PERIOD EXAMPLES</h3>
<p>To specify a time period from Monday through Friday, 9am to 5pm, use a period such as</p>

<pre>        wd {Mon-Fri} hr {9am-4pm}
</pre>
<p>When specifing a range by using -, it is best to think of - as meaning through. It is 9am through 4pm, which is just before 5pm.</p>
<p>To specify a time period from Monday through Friday, 9am to 5pm on Monday, Wednesday, and Friday, and 9am to 3pm on Tuesday and Thursday, use a period such as</p>

<pre>        wd {Mon Wed Fri} hr {9am-4pm}, wd{Tue Thu} hr {9am-2pm}
</pre>
<p>To specify a time period that extends Mon-Fri 9am-5pm, but alternates weeks in a month, use a period such as</p>

<pre>        wk {1 3 5} wd {Mon Wed Fri} hr {9am-4pm}
</pre>
<p>Or how about a period that specifies winter?</p>

<pre>        mo {Nov-Feb}
</pre>
<p>This is equivalent to the previous example:</p>

<pre>        mo {Jan-Feb Nov-Dec}
</pre>
<p>As is</p>

<pre>        mo {jan feb nov dec}
</pre>
<p>And this is too:</p>

<pre>        mo {Jan Feb}, mo {Nov Dec}
</pre>
<p>Wait! So is this:</p>

<pre>        mo {Jan Feb} mo {Nov Dec}
</pre>
<p>To specify a period that describes every other half-hour, use something like</p>

<pre>        minute { 0-29 }
</pre>
<p>To specify the morning, use</p>

<pre>        hour { 12am-11am }
</pre>
<p>Remember, 11am is not 11:00:00am, but rather 11:00:00am - 11:59:59am.</p>
<p>Hmmmm, 5 second blocks could be a fun period...</p>

<pre>        sec {0-4 10-14 20-24 30-34 40-44 50-54}
</pre>
<p>To specify every first half-hour on alternating week days, and the second half-hour the rest of the week, use the period</p>

<pre>        wd {1 3 5 7} min {0-29}, wd {2 4 6} min {30-59}
</pre> <h2>VERSION</h2>
<p>1.25</p> <h2>HISTORY</h2>
<pre>        Version 1.25
        ------------
                - Fixed a bug with matching week on Sundays
                (https://rt.cpan.org/Public/Bug/Display.html?id=100850)
        Version 1.24
        ------------
                - Minor doc update.
        Version 1.23
        ------------
                - Bug fixes:
                    - Validate min and max for right side of hour ranges (e.g.
                      hr { 20-25 } now correctly returns -1)
                    - Range for yd is now 1 to 366
                    - Years are no longer considered to be 365 days long for
                      calculating a 4-digit year.
        Version 1.22
        ------------
                - Fixed tests
        Version 1.21
        ------------
                - Bug fix: Stopped using $' and $`.
        Version 1.20
        ------------
                - Added the ability to specify no time period.
        Version 1.13
        ------------
                - Cleaned up the error checking code.
        Version 1.12
        ------------
                - Updated email and web space information.
        Version 1.11
        ------------
                - Minor bug fix in 1.10.
        Version 1.10
        ------------
                - Released.
</pre> <h2>AUTHOR</h2>
<p>Patrick Ryan &lt;perl@pryan.org&gt; wrote it.</p>
<p>Paul Boyd &lt;pboyd@cpan.org&gt; fixed a few bugs.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997 Patrick Ryan. All rights reserved. This Perl module uses the conditions given by Perl. This module may only be distributed and or modified under the conditions given by Perl.</p>
