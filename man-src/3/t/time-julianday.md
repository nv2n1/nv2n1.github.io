---
title: "Time::JulianDay(3)"
name: "time-julianday"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-julianday/"
description: "Time::JulianDay – Julian calendar manipulations"
---

<p>Time::JulianDay -- Julian calendar manipulations</p> <h2>SYNOPSIS</h2>
<pre><code>        use Time::JulianDay
        $jd = julian_day($year, $month_1_to_12, $day)
        $jd = local_julian_day($seconds_since_1970);
        $jd = gm_julian_day($seconds_since_1970);
        ($year, $month_1_to_12, $day) = inverse_julian_day($jd)
        $dow = day_of_week($jd) 
        print (Sun,Mon,Tue,Wed,Thu,Fri,Sat)[$dow];
        $seconds_since_jan_1_1970 = jd_secondslocal($jd, $hour, $min, $sec)
        $seconds_since_jan_1_1970 = jd_secondsgm($jd, $hour, $min, $sec)
        $seconds_since_jan_1_1970 = jd_timelocal($sec,$min,$hours,$mday,$month_0_to_11,$year)
        $seconds_since_jan_1_1970 = jd_timegm($sec,$min,$hours,$mday,$month_0_to_11,$year)</code></pre><h2>DESCRIPTION</h2>
<p>JulianDay is a package that manipulates dates as number of days since some time a long time ago. It's easy to add and subtract time using julian days...</p>
<p>The day_of_week returned by <b>day_of_week()</b> is 0 for Sunday, and 6 for Saturday and everything else is in between.</p> <h2>ERRATA</h2>
<p>Time::JulianDay is not a correct implementation. There are two problems. The first problem is that Time::JulianDay only works with integers. Julian Day can be fractional to represent time within a day. If you call <b>inverse_julian_day()</b> with a non-integer time, it will often give you an incorrect result.</p>
<p>The second problem is that Julian Days start at noon rather than midnight. The <b>julian_day()</b> function returns results that are too large by 0.5.</p>
<p>What to do about these problems is currently open for debate. I'm tempted to leave the current functions alone and add a second set with more accurate behavior.</p>
<p>There is another implementation in Astro::Time that may be more accurate.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>ORIGINAL AUTHOR</h2>
<p>David Muir Sharnoff</p> <h2>GENESIS</h2>
<p>Based on previous work by Kurt Jaeger, Ian Miller, Gary Puckering (based on Collected Algorithms of the ACM), and the author of Time::Local.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 1996-1999 David Muir Sharnoff. Copyright (C) 2026 Best Practical Solutions, LLC.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
