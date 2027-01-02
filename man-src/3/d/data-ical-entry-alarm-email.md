---
title: "Data::ICal::Entry::Alarm::Email(3)"
name: "data-ical-entry-alarm-email"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-alarm-email/"
description: "Data::ICal::Entry::Alarm::Email – Represents an emailed alarm in an iCalendar file"
---

<p>Data::ICal::Entry::Alarm::Email – Represents an emailed alarm in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $valarm = Data::ICal::Entry::Alarm::Audio-&gt;new();
    $valarm-&gt;add_properties(
        attach =&gt; [ "basic:ftp://host.com/pub/sounds/bell-01.aud", { fmttype =&gt; "audio/basic" } ],
        # Dat*e*::ICal is not a typo here
        trigger   =&gt; [ Date::ICal-&gt;new( epoch =&gt; ... )-&gt;ical, { value =&gt; 'DATE-TIME' } ],
    );
    $vevent-&gt;add_entry($valarm);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::Alarm::Email object represents an emailed alarm attached to a todo item or event in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry::Alarm and accepts all of its methods.</p>
<p>The &quot;attendee&quot; properties are intended as the recipient list of the email; the &quot;summary&quot; as its subject; the &quot;description&quot; as its body; and the &quot;attach&quot; as its attachments.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Data::ICal::Entry::Alarm::Email object; sets its &quot;ACTION&quot; property to &quot;EMAIL&quot;.</p> <h3>mandatory_unique_properties</h3>
<p>In addition to &quot;action&quot; and &quot;trigger&quot; (see &quot;mandatory_unique_properties&quot; in Data::ICal::Entry::Alarm), emailed alarms must also specify a value for &quot;description&quot; and &quot;summary&quot;.</p> <h3>mandatory_repeatable_properties</h3>
<p>According to the iCalendar standard, the &quot;attendee&quot; property must be specified at least once for an emailed alarm.</p> <h3>optional_repeatable_properties</h3>
<p>According to the iCalendar standard, the &quot;attach&quot; property may be specified any number of times for an emailed alarm.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
