---
title: "DateTime::Format::DateParse(3)"
name: "datetime-format-dateparse"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-dateparse/"
description: "DateTime::Format::DateParse – Parses Date::Parse compatible formats"
---

<p>DateTime::Format::DateParse – Parses Date::Parse compatible formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime::Format::DateParse;
    my $dt = DateTime::Format::DateParse-&gt;parse_datetime( $date );
    my $dt = DateTime::Format::DateParse-&gt;parse_datetime( $date, $zone );</code></pre><h2>DESCRIPTION</h2>
<p>This module is a compatibility wrapper around Date::Parse.</p> <h2>USAGE</h2> <h3>Import Parameters</h3>
<p>This module accepts no arguments to it's &quot;import&quot; method and exports no <i>symbols</i>.</p> <h3>Methods</h3>
<p><i>Class Methods</i></p>
<dl> 
<dt>•</dt> 
<dd>parse_datetime($date [, $zone]) <p>Accepts a Date::Parse compatible $date string and optionally a Time::Zone compatible $zone string.</p> <p>Returns a DateTime object.</p> </dd>
</dl> <h2>GOTCHAS</h2>
<ul> <li>If parse_datetime is called on a $date that doesn't know specify a timezone and $zone is not set, then the timezone of the returned DateTime object will be set to the &quot;local&quot; timezone. This is consistent with the behavior of Date::Parse.</li> <li>If parse_datetime is called without a $zone but the $date string <i>does</i> specify a timezone/offset or if parse_datetime is called with a $zone that DateTime::TimeZone does not understand, the returned DateTime object will have it's timezone set to a fixed offset from UTC. This means that &quot;DST&quot; information is not available and date math will not reflect &quot;DST&quot; transitions. This may be resolved for true timezones by using the DateTime::TimeZone::Alias module to &quot;alias&quot; the Time::Zone timezone to an Olson DB name. This may be done automatically in a future release.</li>
</ul> <h2>CREDITS</h2>
<p>Graham Barr (GBARR) &lt;gbarr@pobox.com&gt;, author of Date::Parse</p>
<p>Everyone at the DateTime &quot;Asylum&quot;.</p> <h2>SUPPORT</h2>
<p>Support for this module is provided via the &lt;datetime@perl.org&gt; email list. See &lt;http://lists.perl.org/&gt; for more details.</p> <h2>AUTHOR</h2>
<p>Joshua Hoblitt (JHOBLITT) &lt;jhoblitt@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-6 Joshua Hoblitt. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the licenses can be found in the <i>LICENSE</i> file included with this module, or in perlartistic and perlgpl as supplied with Perl 5.8.1 and later.</p> <h2>SEE ALSO</h2>
<p>Date::Parse, Time::Zone, DateTime, DateTime::TimeZone, DateTime::TimeZone::Alias, &lt;http://datetime.perl.org/&gt;</p>
