---
title: "Data::ICal::Entry::Alarm::Procedure(3)"
name: "data-ical-entry-alarm-procedure"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-alarm-procedure/"
description: "Data::ICal::Entry::Alarm::Procedure – Represents a procedure-call alarm in an iCalendar file"
---

<p>Data::ICal::Entry::Alarm::Procedure – Represents a procedure-call alarm in an iCalendar file</p> <h2>SYNOPSIS</h2>
<pre><code>    my $valarm = Data::ICal::Entry::Alarm::Procedure-&gt;new();
    $valarm-&gt;add_properties(
        attach =&gt; [ "ftp://host.com/novo-procs/felizano.exe", { fmttype =&gt; "application/binary" } ],
        # Dat*e*::ICal is not a typo here
        trigger   =&gt; [ Date::ICal-&gt;new( epoch =&gt; ... )-&gt;ical, { value =&gt; 'DATE-TIME' } ],
    );
    $vevent-&gt;add_entry($valarm);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::Alarm::Procedure object represents an alarm that calls a procedure (in some application-defined way), which is attached to a todo item or event in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry::Alarm and accepts all of its methods.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Data::ICal::Entry::Alarm::Procedure object; sets its &quot;ACTION&quot; property to &quot;PROCEDURE&quot;.</p> <h3>optional_unique_properties</h3>
<p>In addition to &quot;duration&quot; and &quot;repeat&quot; (see &quot;optional_unique_properties&quot; in Data::ICal::Entry::Alarm), procedure-call alarms may also specify a value for &quot;description&quot;.</p> <h3>mandatory_unique_properties</h3>
<p>In addition to &quot;action&quot; and &quot;trigger&quot; (see &quot;mandatory_unique_properties&quot; in Data::ICal::Entry::Alarm), procedure-call alarms must also specify a value for &quot;attach&quot;.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
