---
title: "DateTime::LeapSecond(3)"
name: "datetime-leapsecond"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-leapsecond/"
description: "DateTime::LeapSecond – leap seconds table and utilities"
---

<p>DateTime::LeapSecond – leap seconds table and utilities</p> <h2>VERSION</h2>
<p>version 1.65</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime;
    use DateTime::LeapSecond;
    print "Leap seconds between years 1990 and 2000 are ";
    print DateTime::Leapsecond::leap_seconds($utc_rd_2000)
        - DateTime::Leapsecond::leap_seconds($utc_rd_1990);</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to calculate leap seconds for a given Rata Die day. It is used when DateTime cannot compile the XS version of this code.</p>
<p>This library is known to be accurate for dates until Jun 2020.</p>
<p>There are no leap seconds before 1972, because that's the year this system was implemented.</p>
<ul> <li>leap_seconds($rd) <p>Returns the number of accumulated leap seconds for a given day.</p> </li> <li>extra_seconds($rd) <p>Returns the number of leap seconds for a given day, in the range -2 .. 2.</p> </li> <li>day_length($rd) <p>Returns the number of seconds for a given day, in the range 86398 .. 86402.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>&lt;http://hpiers.obspm.fr/eop-pc/earthor/utc/leapsecond.html&gt;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime.pm/issues&gt;.</p>
<p>There is a mailing list available for users of this distribution, &lt;mailto:datetime@perl.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime can be found at &lt;https://github.com/houseabsolute/DateTime.pm&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2003 - 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
