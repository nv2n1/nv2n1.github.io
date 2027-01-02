---
title: "Data::ICal::Entry::TimeZone(3)"
name: "data-ical-entry-timezone"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-timezone/"
description: "Data::ICal::Entry::TimeZone – Represents a time zone definition in an iCalendar file"
---

<p>Data::ICal::Entry::TimeZone – Represents a time zone definition in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $vtimezone = Data::ICal::Entry::TimeZone-&gt;new();
    $vtimezone-&gt;add_properties(
        tzid =&gt; "US-Eastern",
        tzurl =&gt; "http://zones.stds_r_us.net/tz/US-Eastern"
    );
    $vtimezone-&gt;add_entry($daylight); # daylight/ standard not yet implemented
    $vtimezone-&gt;add_entry($standard); # :-(
    $calendar-&gt;add_entry($vtimezone);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::TimeZone object represents the declaration of a time zone in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry and accepts all of its methods.</p>
<p>This module is not yet useful, because every time zone declaration needs to contain at least one &quot;STANDARD&quot; or &quot;DAYLIGHT&quot; component, and these have not yet been implemented.</p> <h2>METHODS</h2> <h3>ical_entry_type</h3>
<p>Returns &quot;VTIMEZONE&quot;, its iCalendar entry name.</p> <h3>optional_unique_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified at most one time for a time zone declaration:</p>

<pre>        last-modified tzurl
</pre> <h3>mandatory_unique_properties</h3>
<p>According to the iCalendar standard, the &quot;tzid&quot; property must be specified exactly one time in a time zone declaration.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
