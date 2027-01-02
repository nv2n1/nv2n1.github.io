---
title: "DateTime::Calendar::Julian(3)"
name: "datetime-calendar-julian"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-calendar-julian/"
description: "DateTime::Calendar::Julian – Dates in the Julian calendar"
---

<p>DateTime::Calendar::Julian – Dates in the Julian calendar</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Calendar::Julian;
  $dt = DateTime::Calendar::Julian-&gt;new( year  =&gt; 964,
                                         month =&gt; 10,
                                         day   =&gt; 16,
                                       );
  # convert Julian-&gt;Gregorian...
  $dtgreg = DateTime-&gt;from_object( object =&gt; $dt );
  print $dtgreg-&gt;datetime;  # prints '0964-10-21T00:00:00'
  # ... and back again
  $dtjul = DateTime::Calendar::Julian-&gt;from_object( object =&gt; $dtgreg );
  print $dtjul-&gt;datetime;  # prints '0964-10-16J00:00:00'</code></pre><h2>DESCRIPTION</h2>
<p>DateTime::Calendar::Julian implements the Julian Calendar. This module implements all methods of DateTime; see the <b><a href="/docs/linux/man/3-datetime/">DateTime</a></b>(3) manpage for all methods.</p> <h2>METHODS</h2>
<p>This module implements one additional method besides the ones from DateTime, and changes the output of one other method.</p>
<ul> <li>calendar_name <p>Returns 'Julian'.</p> </li> <li>gregorian_deviation <p>Returns the difference in days between the Gregorian and the Julian calendar.</p> </li> <li>datetime  <pre>  print $dt-&gt;datetime( $sep ), &quot;\n&quot;;
    </pre> <p>This method is equivalent to</p>  <pre>  join $sep, $dt-&gt;ymd( '-' ), $dt-&gt;hms( ':' );
    </pre> <p>The $sep argument defaults to 'J'.</p> <p><b>Caveat:</b> the optional argument was added to this method in version 1.02, to belatedly track a change made in DateTime version 1.43 released 2017-05-29. Fixing this restores the original stringification behavior of this class, which was to return an ISO-8601 string unless a formatter was set. Before this change, the stringification separated date and time with either a 'T' or a 'J', depending on which version of DateTime was installed.</p> </li>
</ul>
<p><b>Note</b> that as of version &quot;0.106_01&quot;, methods related to quarters should work.</p> <h2>BACKGROUND</h2>
<p>The Julian calendar was introduced by Julius Caesar in 46BC. It featured a twelve-month year of 365 days, with a leap year in February every fourth year. This calendar was adopted by the Christian church in 325AD. Around 532AD, Dionysius Exiguus moved the starting point of the Julian calendar to the calculated moment of birth of Jesus Christ. Apart from differing opinions about the start of the year (often January 1st, but also Christmas, Easter, March 25th and other dates), this calendar remained unchanged until the calendar reform of pope Gregory XIII in 1582. Some backward countries, however, used the Julian calendar until the 18th century or later.</p>
<p>This module uses the proleptic Julian calendar for years before 532AD, or even 46BC. This means that dates are calculated as if this calendar had existed unchanged from the beginning of time. The assumption is made that January 1st is the first day of the year.</p>
<p>Note that BC years are given as negative numbers, with 0 denoting the year 1BC (there was no year 0AD!), -1 the year 2BC, etc.</p> <h2>SUPPORT</h2>
<p>Support for this module is provided via the <i>datetime@perl.org</i> email list. See &lt;https://lists.perl.org/&gt; for more details.</p>
<p>Please report bugs to &lt;https://github.com/trwyant/perl-DateTime-Calendar-Julian/issues&gt; or in electronic mail to <i>harryfmudd@comcast.net</i>.</p> <h2>AUTHOR</h2>
<p>Eugene van der Pijll &lt;pijll@gmx.net&gt;</p>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2003 Eugene van der Pijll. All rights reserved.</p>
<p>Copyright (C) 2018-2022, 2026 Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>DateTime::Calendar::Christian</p>
<p>datetime@perl.org mailing list</p>
<p>&lt;http://datetime.perl.org/&gt;</p>
