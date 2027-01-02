---
title: "Data::ICal::Entry::FreeBusy(3)"
name: "data-ical-entry-freebusy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-freebusy/"
description: "Data::ICal::Entry::FreeBusy – Represents blocks of free and busy time in an iCalendar file"
---

<p>Data::ICal::Entry::FreeBusy – Represents blocks of free and busy time in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $vfreebusy = Data::ICal::Entry::FreeBusy-&gt;new();
    $vfreebusy-&gt;add_properties(
        organizer =&gt; 'MAILTO:jsmith@host.com',
        # Dat*e*::ICal is not a typo here
        freebusy   =&gt; Date::ICal-&gt;new( epoch =&gt; ... )-&gt;ical . '/' . Date::ICal-&gt;new( epoch =&gt; ... )-&gt;ical,
    );
    $calendar-&gt;add_entry($vfreebusy);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::FreeBusy object represents a request for information about free and busy time or a reponse to such a request, in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry and accepts all of its methods.</p> <h2>METHODS</h2> <h3>ical_entry_type</h3>
<p>Returns &quot;VFREEBUSY&quot;, its iCalendar entry name.</p> <h3>mandatory_unique_properties</h3>
<p>The &quot;uid&quot; property is mandatory if &quot;rfc_strict&quot; was passed to &quot;new&quot; in Data::ICal.</p> <h3>optional_unique_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified at most one time for a free/busy entry:</p>

<pre>        contact  dtstart  dtend  duration  dtstamp
        organizer  uid  url
</pre> <h3>optional_repeatable_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified any number of times for free/busy entry:</p>

<pre>        attendee comment freebusy request-status
</pre> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
