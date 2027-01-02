---
title: "Time::y2038(3)"
name: "time-y2038"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-y2038/"
description: "Time::y2038 – Versions of Perl's time functions which work beyond 2038"
---

<p>Time::y2038 – Versions of Perl's time functions which work beyond 2038</p> <h2>SYNOPSIS</h2>
<pre><code>    use Time::y2038;
    print scalar gmtime 2**52;  # Sat Dec  6 03:48:16 142715360</code></pre><h2>DESCRIPTION</h2>
<p>On many computers, Perl's time functions will not work past the year 2038. This is a design fault in the underlying C libraries Perl uses. Time::y2038 provides replacements for those functions which will work accurately +/1 142 million years.</p>
<p>This only imports the functions into your namespace. To replace it everywhere, see Time::y2038::Everywhere.</p>
<p>Replaces the following functions:</p>
<p><b><i>gmtime()</i></b><i></i></p>
<p>See &quot;gmtime&quot; in perlfunc for details.</p>
<p><b><i>localtime()</i></b><i></i></p>
<p>See &quot;localtime&quot; in perlfunc for details.</p>
<p><b><i>timegm()</i></b><i></i></p>

<pre>    my $time = timegm($sec, $min, $hour, $month_day, $month, $year);
</pre>
<p>The inverse of gmtime(), takes a date and returns the coorsponding $time (number of seconds since Midnight, January 1st, 1970 GMT). All values are the same as gmtime() so $month is 0..11 (January is 0) and the $year is years since 1900 (2008 is 108).</p>

<pre>    # June 4, 1906 03:02:01 GMT
    my $time = timegm(1, 2, 3, 4, 5, 6);
</pre>
<p><b>timegm()</b> can take two additional arguments which are always ignored. This lets you feed the results from <b>gmtime()</b> back into <b>timegm()</b> without having to strip the arguments off.</p>
<p>The following is always true:</p>

<pre>    timegm(gmtime($time)) == $time;
</pre>
<p><b><i>timelocal()</i></b><i></i></p>

<pre>    my $time = timelocal($sec, $min, $hour, $mday, $month, $year);
    my $time = timelocal($sec, $min, $hour, $mday, $month, $year, $wday, $yday, $isdst);
</pre>
<p>Like timegm(), but interprets the date in the current time zone.</p>
<p>timelocal() will normally figure out if daylight savings time is in effect, but if $isdst is given this will override that check. This is mostly useful to resolve ambiguous times around &quot;fall back&quot; when the hour between 1am and 2am occurs twice.</p>

<pre>    # Sun Nov  4 00:59:59 2007
    print timelocal(59, 59, 0, 4, 10, 107);  # 1194163199
    # Sun Nov  4 01:00:00 2007 DST, one second later
    print timelocal(0, 0, 1, 4, 10, 107, undef, undef, 1);  # 1194163200
    # Sun Nov  4 01:00:00 2007 no DST, one hour later
    print timelocal(0, 0, 1, 4, 10, 107, undef, undef, 0);  # 1194166800
</pre>
<p>$wday and $yday are ignored. They are only there for compatibility with the return value of localtime().</p> <h2>LIMITATIONS</h2>
<p>The safe range of times is +/ 2**52 (about 142 million years).</p>
<p>Although the underlying time library can handle times from -2**63 to 2**63-1 (about +/- 292 billion years) Perl uses floating point numbers internally and so accuracy degrates after 2**52.</p> <h2>BUGS &amp; FEEDBACK</h2>
<p>See <i>http://rt.cpan.org/Dist/Display.html?Queue=Time-y2038</i> to report and view bugs.</p>
<p>If you like the module, please drop the author an email.</p>
<p>The latest version of this module can be found at <i>http://y2038.googlecode.com/</i> and the repository is at <i>http://y2038.googlecode.com/svn/trunk/</i> in <i>perl/Time-y2038</i>. You have to check out the whole repository because there are symlinks.</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>LICENSE &amp; COPYRIGHT</h2>
<p>Copyright 2008-2010 Michael G Schwern</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://www.perl.com/perl/misc/Artistic.html</i></p> <h2>SEE ALSO</h2>
<p>Time::y2038::Everywhere overrides <b>localtime()</b> and <b>gmtime()</b> across the whole program.</p>
<p>The y2038 project at <i>http://y2038.googlecode.com/</i></p>
<p>&lt;http://xkcd.com/376/&gt;</p>
