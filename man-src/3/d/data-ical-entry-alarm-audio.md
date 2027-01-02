---
title: "Data::ICal::Entry::Alarm::Audio(3)"
name: "data-ical-entry-alarm-audio"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-alarm-audio/"
description: "Data::ICal::Entry::Alarm::Audio – Represents an audio alarm in an iCalendar file"
---

<p>Data::ICal::Entry::Alarm::Audio – Represents an audio alarm in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $valarm = Data::ICal::Entry::Alarm::Audio-&gt;new();
    $valarm-&gt;add_properties(
        attach =&gt; [ "ftp://host.com/pub/sounds/bell-01.aud", { fmttype =&gt; "audio/basic" } ],
        # Dat*e*::ICal is not a typo here
        trigger   =&gt; [ Date::ICal-&gt;new( epoch =&gt; ... )-&gt;ical, { value =&gt; 'DATE-TIME' } ],
    );
    $vevent-&gt;add_entry($valarm);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::Alarm::Audio object represents an audio alarm attached to a todo item or event in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry::Alarm and accepts all of its methods.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Data::ICal::Entry::Alarm::Audio object; sets its &quot;ACTION&quot; property to &quot;AUDIO&quot;.</p> <h3>optional_unique_properties</h3>
<p>In addition to &quot;duration&quot; and &quot;repeat&quot; (see &quot;optional_unique_properties&quot; in Data::ICal::Entry::Alarm), audio alarms may specify a value for &quot;attach&quot;.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
