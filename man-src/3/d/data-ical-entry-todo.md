---
title: "Data::ICal::Entry::Todo(3)"
name: "data-ical-entry-todo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-todo/"
description: "Data::ICal::Entry::Todo – Represents a to-do entry in an iCalendar file"
---

<p>Data::ICal::Entry::Todo – Represents a to-do entry in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $vtodo = Data::ICal::Entry::Todo-&gt;new();
    $vtodo-&gt;add_properties(
        summary   =&gt; "go to sleep",
        status    =&gt; 'INCOMPLETE',
        # Dat*e*::ICal is not a typo here
        dtstart   =&gt; Date::ICal-&gt;new( epoch =&gt; time )-&gt;ical,
    );
    $calendar-&gt;add_entry($vtodo);
    $vtodo-&gt;add_entry($alarm);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::Todo object represents a single to-do entry in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry and accepts all of its methods.</p> <h2>METHODS</h2> <h3>ical_entry_type</h3>
<p>Returns &quot;VTODO&quot;, its iCalendar entry name.</p> <h3>mandatory_unique_properties</h3>
<p>The &quot;uid&quot; property is mandatory if &quot;rfc_strict&quot; was passed to &quot;new&quot; in Data::ICal.</p> <h3>optional_unique_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified at most one time for a to-do item:</p>

<pre>      class  completed  created  description  dtstamp
      dtstart  geo  last-modified  location  organizer
      percent-complete  priority  recurrence-id  sequence  status
      summary  uid  url
</pre>
<p>In addition, &quot;due&quot; and &quot;duration&quot; may be specified at most once each, but not both in the same entry (though this restriction is not enforced).</p>
<p>Or if &quot;vcal10 =&gt; 1&quot;:</p>

<pre>        class dcreated completed description dtstart due
        last-modified location rnum priority
        sequence status summary transp
        url uid
</pre> <h3>optional_repeatable_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified any number of times for a to-do item:</p>

<pre>      attach  attendee  categories  comment  contact
      exdate  exrule  request-status  related-to  resources
      rdate  rrule
</pre>
<p>Or if &quot;vcal10 =&gt; 1&quot;:</p>

<pre>        aalarm  attach  attendee  categories
        dalarm  exdate  exrule  malarm  palarm  related-to
        resources  rdate  rrule
</pre> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
