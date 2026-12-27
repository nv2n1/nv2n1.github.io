---
title: "Time::Local(3)"
name: "time-local"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-local/"
description: "Time::Local – Efficiently compute time from local and GMT time"
---

<p>Time::Local – Efficiently compute time from local and GMT time</p> <h2>VERSION</h2>
<p>version 1.35</p> <h2>SYNOPSIS</h2>
<pre><code>    use Time::Local qw( timelocal_posix timegm_posix );
    my $time = timelocal_posix( $sec, $min, $hour, $mday, $mon, $year );
    my $time = timegm_posix( $sec, $min, $hour, $mday, $mon, $year );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions that are the inverse of built-in perl functions localtime() and gmtime(). They accept a date as a six-element array, and return the corresponding <a href="/docs/linux/man/2-time/">time</a>(2) value in seconds since the system epoch (Midnight, January 1, 1970 GMT on Unix, for example). This value can be positive or negative, though POSIX only requires support for positive values, so dates before the system's epoch may not work on all operating systems.</p>
<p>It is worth drawing particular attention to the expected ranges for the values provided. The value for the day of the month is the actual day (i.e. 1..31), while the month is the number of months since January (0..11). This is consistent with the values returned from localtime() and gmtime().</p> <h2>FUNCTIONS</h2> <h3>timelocal_posix() and timegm_posix()</h3>
<p><i>Since version 1.30.</i></p>
<p>These functions are the exact inverse of Perl's built-in &quot;localtime&quot; and &quot;gmtime&quot; functions. That means that calling &quot;timelocal_posix( localtime($value) )&quot; will always give you the same $value you started with. The same applies to &quot;timegm_posix( gmtime($value) )&quot;.</p>
<p>The one exception is when the value returned from localtime() represents an ambiguous local time because of a DST change. See the documentation below for more details.</p>
<p>These functions expect the year value to be the number of years since 1900, which is what the localtime() and gmtime() built-ins returns.</p>
<p>They perform range checking by default on the input $sec, $min, $hour, $mday, and $mon values and will croak (using Carp::croak()) if given a value outside the allowed ranges.</p>
<p>While it would be nice to make this the default behavior, that would almost certainly break a lot of code, so you must explicitly import these functions and use them instead of the default timelocal() and timegm().</p>
<p>You are <b>strongly</b> encouraged to use these functions in any new code which uses this module. It will almost certainly make your code's behavior less surprising.</p> <h3>timelocal_modern() and timegm_modern()</h3>
<p><i>Since version 1.27.</i></p>
<p>When &quot;Time::Local&quot; was first written, it was a common practice to represent years as a two-digit value like 99 for 1999 or 1 for 2001. This caused all sorts of problems (google &quot;Y2K problem&quot; if you're very young) and developers eventually realized that this was a terrible idea.</p>
<p>The default exports of timelocal() and timegm() do a complicated calculation when given a year value less than 1000. This leads to surprising results in many cases. See &quot;Year Value Interpretation&quot; for details.</p>
<p>The &quot;time*_modern()&quot; functions do not do this year munging and simply take the year value as provided.</p>
<p>They perform range checking by default on the input $sec, $min, $hour, $mday, and $mon values and will croak (using Carp::croak()) if given a value outside the allowed ranges.</p> <h3>timelocal() and timegm()</h3>
<p>This module exports two functions by default, timelocal() and timegm().</p>
<p>They perform range checking by default on the input $sec, $min, $hour, $mday, and $mon values and will croak (using Carp::croak()) if given a value outside the allowed ranges.</p>
<p><b>Warning: The year value interpretation that these functions and their nocheck</b> <b>variants use will almost certainly lead to bugs in your code, if not now, then</b> <b>in the future. You are strongly discouraged from using these in new code, and</b> <b>you should convert old code to using either the </b><b>*_posix</b><b> or </b><b>*_modern</b><b></b> <b>functions if possible.</b></p> <h3>timelocal_nocheck() and timegm_nocheck()</h3>
<p>If you are working with data you know to be valid, you can use the &quot;nocheck&quot; variants, timelocal_nocheck() and timegm_nocheck(). These variants must be explicitly imported.</p>
<p>If you supply data which is not valid (month 27, second 1,000) the results will be unpredictable (so don't do that).</p>
<p>Note that my benchmarks show that this is just a 3% speed increase over the checked versions, so unless calling &quot;Time::Local&quot; is the hottest spot in your application, using these nocheck variants is unlikely to have much impact on your application.</p> <h3>Year Value Interpretation</h3>
<p><b>This does not apply to the </b><b>*_posix</b><b> or </b><b>*_modern</b><b> functions. Use those</b> <b>exports if you want to ensure consistent behavior as your code ages.</b></p>
<p>Strictly speaking, the year should be specified in a form consistent with localtime(), i.e. the offset from 1900. In order to make the interpretation of the year easier for humans, however, who are more accustomed to seeing years as two-digit or four-digit values, the following conventions are followed:</p>
<ul> <li>Years greater than 999 are interpreted as being the actual year, rather than the offset from 1900. Thus, 1964 would indicate the year Martin Luther King won the Nobel prize, not the year 3864.</li> <li>Years in the range 100..999 are interpreted as offset from 1900, so that 112 indicates 2012. This rule also applies to years less than zero (but see note below regarding date range).</li> <li>Years in the range 0..99 are interpreted as shorthand for years in the rolling &quot;current century,&quot; defined as 50 years on either side of the current year. Thus, today, in 1999, 0 would refer to 2000, and 45 to 2045, but 55 would refer to 1955. Twenty years from now, 55 would instead refer to 2055. This is messy, but matches the way people currently think about two digit dates. Whenever possible, use an absolute four digit year instead.</li>
</ul>
<p>The scheme above allows interpretation of a wide range of dates, particularly if 4-digit years are used. But it also means that the behavior of your code changes as time passes, because the rolling &quot;current century&quot; changes each year.</p> <h3>Limits of time_t</h3>
<p>On perl versions older than 5.12.0, the range of dates that can be actually be handled depends on the size of &quot;time_t&quot; (usually a signed integer) on the given platform. Currently, this is 32 bits for most systems, yielding an approximate range from Dec 1901 to Jan 2038.</p>
<p>Both timelocal() and timegm() croak if given dates outside the supported range.</p>
<p>As of version 5.12.0, perl has stopped using the time implementation of the operating system it's running on. Instead, it has its own implementation of those routines with a safe range of at least +/- 2**52 (about 142 million years)</p> <h3>Ambiguous Local Times (DST)</h3>
<p>Because of DST changes, there are many time zones where the same local time occurs for two different GMT times on the same day. For example, in the &quot;Europe/Paris&quot; time zone, the local time of 2001-10-28 02:30:00 can represent either 2001-10-28 00:30:00 GMT, <b>or</b> 2001-10-28 01:30:00 GMT.</p>
<p>When given an ambiguous local time, the <b>timelocal()</b> function will always return the epoch for the <i>earlier</i> of the two possible GMT times.</p> <h3>Non-Existent Local Times (DST)</h3>
<p>When a DST change causes a locale clock to skip one hour forward, there will be an hour's worth of local times that don't exist. Again, for the &quot;Europe/Paris&quot; time zone, the local clock jumped from 2001-03-25 01:59:59 to 2001-03-25 03:00:00.</p>
<p>If the timelocal() function is given a non-existent local time, it will simply return an epoch value for the time one hour later.</p> <h3>Negative Epoch Values</h3>
<p>On perl version 5.12.0 and newer, negative epoch values are fully supported.</p>
<p>On older versions of perl, negative epoch (&quot;time_t&quot;) values, which are not officially supported by the POSIX standards, are known not to work on some systems. These include MacOS (pre-OSX) and Win32.</p>
<p>On systems which do support negative epoch values, this module should be able to cope with dates before the start of the epoch, down the minimum value of time_t for the system.</p> <h2>IMPLEMENTATION</h2>
<p>These routines are quite efficient and yet are always guaranteed to agree with localtime() and gmtime(). We manage this by caching the start times of any months we've seen before. If we know the start time of the month, we can always calculate any time within the month. The start times are calculated using a mathematical formula. Unlike other algorithms that do multiple calls to gmtime().</p>
<p>The timelocal() function is implemented using the same cache. We just assume that we're translating a GMT time, and then fudge it when we're done for the timezone and daylight savings arguments. Note that the timezone is evaluated for each date because countries occasionally change their official timezones. Assuming that localtime() corrects for these changes, this routine will also be correct.</p> <h2>AUTHORS EMERITUS</h2>
<p>This module is based on a Perl 4 library, timelocal.pl, that was included with Perl 4.036, and was most likely written by Tom Christiansen.</p>
<p>The current version was written by Graham Barr.</p> <h2>BUGS</h2>
<p>The whole scheme for interpreting two-digit years can be considered a bug.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Time-Local/issues&gt;.</p>
<p>There is a mailing list available for users of this distribution, &lt;mailto:datetime@perl.org&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Time-Local can be found at &lt;https://github.com/houseabsolute/Time-Local&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Gregory Oschwald &lt;oschwald@gmail.com&gt;</li> <li>J. Nick Koston &lt;nick@cpanel.net&gt;</li> <li>Tom Wyant &lt;wyant@cpan.org&gt;</li> <li>Unknown &lt;unknown@example.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1997 - 2023 by Graham Barr &amp; Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
