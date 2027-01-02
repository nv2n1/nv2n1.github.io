---
title: "Time::DaysInMonth(3)"
name: "time-daysinmonth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-daysinmonth/"
description: "Time::DaysInMonth – simply report the number of days in a month"
---

<p>Time::DaysInMonth -- simply report the number of days in a month</p> <h2>SYNOPSIS</h2>
<pre><code>        use Time::DaysInMonth;
        $days = days_in($year, $month_1_to_12);
        $leapyear = is_leap($year);</code></pre><h2>DESCRIPTION</h2>
<p>DaysInMonth is simply a package to report the number of days in a month. That's all it does. Really!</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>ORIGINAL AUTHOR</h2>
<p>David Muir Sharnoff</p> <h2>BUGS</h2>
<p>This only deals with the &quot;modern&quot; calendar. Look elsewhere for historical time and date support.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 1996-1999 David Muir Sharnoff. Copyright (C) 2026 Best Practical Solutions, LLC.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
