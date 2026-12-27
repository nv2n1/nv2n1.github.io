---
title: "Time::Seconds(3)"
name: "time-seconds"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-seconds/"
description: "Time::Seconds – a simple API to convert seconds to other date values"
---

<p>Time::Seconds – a simple API to convert seconds to other date values</p> <h2>SYNOPSIS</h2>
<pre><code>    use Time::Piece;
    use Time::Seconds;
    
    my $t = localtime;
    $t += ONE_DAY;
    
    my $t2 = localtime;
    my $s = $t - $t2;
    
    print "Difference is: ", $s-&gt;days, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module is part of the Time::Piece distribution. It allows the user to find out the number of minutes, hours, days, weeks or years in a given number of seconds. It is returned by Time::Piece when you delta two Time::Piece objects.</p>
<p>Time::Seconds also exports the following constants:</p>

<pre>    ONE_DAY
    ONE_WEEK
    ONE_HOUR
    ONE_MINUTE
    ONE_MONTH
    ONE_YEAR
    ONE_FINANCIAL_MONTH
    LEAP_YEAR
    NON_LEAP_YEAR
</pre>
<p>Since perl does not (yet?) support constant objects, these constants are in seconds only, so you cannot, for example, do this: &quot;print ONE_WEEK-&gt;minutes;&quot;</p> <h2>METHODS</h2>
<p>The following methods are available:</p>

<pre>    my $val = Time::Seconds-&gt;new(SECONDS)
    $val-&gt;seconds;
    $val-&gt;minutes;
    $val-&gt;hours;
    $val-&gt;days;
    $val-&gt;weeks;
    $val-&gt;months;
    $val-&gt;financial_months; # 30 days
    $val-&gt;years;
    $val-&gt;pretty; # gives English representation of the delta
</pre>
<p>The usual arithmetic (+,-,+=,-=) is also available on the objects.</p>
<p>The methods make the assumption that there are 24 hours in a day, 7 days in a week, 365.24225 days in a year and 12 months in a year. (from The Calendar FAQ at http://www.tondering.dk/claus/calendar.html)</p> <h2>AUTHOR</h2>
<p>Matt Sergeant, matt@sergeant.org</p>
<p>Tobias Brox, tobiasb@tobiasb.funcom.com</p>
<p>Balázs Szabó (dLux), dlux@kapu.hu</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2001, Larry Wall.</p>
<p>This module is free software, you may distribute it under the same terms as Perl.</p> <h2>Bugs</h2>
<p>Currently the methods aren't as efficient as they could be, for reasons of clarity. This is probably a bad idea.</p>
