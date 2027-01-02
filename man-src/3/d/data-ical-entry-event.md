---
title: "Data::ICal::Entry::Event(3)"
name: "data-ical-entry-event"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-event/"
description: "Data::ICal::Entry::Event – Represents an event in an iCalendar file"
---

<p>Data::ICal::Entry::Event – Represents an event in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $vevent = Data::ICal::Entry::Event-&gt;new();
    $vevent-&gt;add_properties(
        summary =&gt; "my party",
        description =&gt; "I'll cry if I want to",
        # Dat*e*::ICal is not a typo here
        dtstart   =&gt; Date::ICal-&gt;new( epoch =&gt; time )-&gt;ical,
    );
    $calendar-&gt;add_entry($vevent);
    $vevent-&gt;add_entry($alarm);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::Event object represents a single event in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry and accepts all of its methods.</p> <h2>METHODS</h2> <h3>ical_entry_type</h3>
<p>Returns &quot;VEVENT&quot;, its iCalendar entry name.</p> <h3>mandatory_unique_properties</h3>
<p>The &quot;uid&quot; property is mandatory if &quot;rfc_strict&quot; was passed to &quot;new&quot; in Data::ICal.</p> <h3>optional_unique_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified at most one time for an event:</p>

<pre>        class  created  description  dtstart  geo
        last-modified  location  organizer  priority
        dtstamp  sequence  status  summary  transp
        uid  url  recurrence-id
</pre>
<p>In addition, &quot;dtend&quot; and &quot;duration&quot; may be specified at most once each, but not both in the same entry (though this restriction is not enforced).</p>
<p>Or if &quot;vcal10 =&gt; 1&quot;:</p>

<pre>        class dcreated completed description dtstart dtend
        last-modified location rnum priority
        sequence status summary transp
        url uid
</pre> <h3>optional_repeatable_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified any number of times for an event:</p>

<pre>        attach  attendee  categories  comment
        contact  exdate  exrule  request-status  related-to
        resources  rdate  rrule
</pre>
<p>Or if &quot;vcal10 =&gt; 1&quot;:</p>

<pre>        aalarm  attach  attendee  categories
        dalarm  exdate  exrule  malarm  palarm  related-to
        resources  rdate  rrule
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Data::ICal::DateTime</dt> 
<dd>For date parsing and formatting, including denoting &quot;all day&quot; events, considering using this module. Because it's a &quot;mix in&quot;, you can still use all the methods here as well as the new date handling methods it defines.</dd>
</dl> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
