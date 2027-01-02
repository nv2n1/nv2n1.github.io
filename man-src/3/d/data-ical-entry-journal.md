---
title: "Data::ICal::Entry::Journal(3)"
name: "data-ical-entry-journal"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-journal/"
description: "Data::ICal::Entry::Journal – Represents a journal entry in an iCalendar file"
---

<p>Data::ICal::Entry::Journal – Represents a journal entry in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $vjournal = Data::ICal::Entry::Journal-&gt;new();
    $vjournal-&gt;add_properties(
        summary =&gt; "Minutes of my party",
        description =&gt; "I cried because I wanted to.",
        # Dat*e*::ICal is not a typo here
        dtstart   =&gt; Date::ICal-&gt;new( epoch =&gt; time )-&gt;ical,
    );
    $calendar-&gt;add_entry($vjournal);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::Journal object represents a single journal entry in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry and accepts all of its methods.</p> <h2>METHODS</h2> <h3>ical_entry_type</h3>
<p>Returns &quot;VJOURNAL&quot;, its iCalendar entry name.</p> <h3>mandatory_unique_properties</h3>
<p>The &quot;uid&quot; property is mandatory if &quot;rfc_strict&quot; was passed to &quot;new&quot; in Data::ICal.</p> <h3>optional_unique_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified at most one time for a journal entry:</p>

<pre>    class  created  description  dtstart  dtstamp
    last-modified  organizer  recurrence-id  sequence  status
    summary  uid  url
</pre> <h3>optional_repeatable_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified any number of times for a journal entry:</p>

<pre>        attach  attendee  categories  comment
        contact  exdate  exrule  related-to  rdate
        rrule  request-status
</pre> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
