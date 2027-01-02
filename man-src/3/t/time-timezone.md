---
title: "Time::Timezone(3)"
name: "time-timezone"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-timezone/"
description: "Time::Timezone – miscellaneous timezone manipulations routines"
---

<p>Time::Timezone -- miscellaneous timezone manipulations routines</p> <h2>SYNOPSIS</h2>
<pre><code>        use Time::Timezone;
        print tz2zone();
        print tz2zone($ENV{'TZ'});
        print tz2zone($ENV{'TZ'}, time());
        print tz2zone($ENV{'TZ'}, undef, $isdst);
        $offset = tz_local_offset();
        $offset = tz_offset($TZ);</code></pre><h2>DESCRIPTION</h2>
<p>This is a collection of miscellaneous timezone manipulation routines.</p>
<p>tz2zone() parses the TZ environment variable and returns a timezone string suitable for inclusion in date-like output. It optionally takes a timezone string, a time, and a is-dst flag.</p>
<p>tz_local_offset() determines the offset from GMT time in seconds. It only does the calculation once.</p>
<p>tz_offset() determines the offset from GMT in seconds of a specified timezone.</p>
<p>tz_name() determines the name of the timezone based on its offset</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>ORIGINAL AUTHORS</h2>
<p>Graham Barr, David Muir Sharnoff, Paul Foley</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2026 Best Practical Solutions, LLC.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
