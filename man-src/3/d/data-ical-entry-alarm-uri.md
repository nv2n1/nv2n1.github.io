---
title: "Data::ICal::Entry::Alarm::URI(3)"
name: "data-ical-entry-alarm-uri"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-alarm-uri/"
description: "Data::ICal::Entry::Alarm::URI – Represents notification via a custom URI"
---

<p>Data::ICal::Entry::Alarm::URI – Represents notification via a custom URI</p> <h2>SYNOPSIS</h2>
<pre><code>    my $valarm = Data::ICal::Entry::Alarm::URI-&gt;new();
    $valarm-&gt;add_properties(
        uri =&gt; "sms:+15105550101?body=hello%20there",
        # Dat*e*::ICal is not a typo here
        trigger   =&gt; [ Date::ICal-&gt;new( epoch =&gt; ... )-&gt;ical, { value =&gt; 'DATE-TIME' } ],
    );
    $vevent-&gt;add_entry($valarm);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::Alarm::URI object represents an alarm that notifies via arbitrary URI which is attached to a todo item or event in an iCalendar file. (Note that the iCalendar RFC refers to entries as &quot;components&quot;.) It is a subclass of Data::ICal::Entry::Alarm and accepts all of its methods.</p>
<p>This element is not included in the official iCal RFC, but is rather an unaccepted draft standard; see &lt;https://tools.ietf.org/html/draft-daboo-valarm-extensions-04#section-6&gt; <b>Its interoperability and support is thus limited.</b> This is alarm type is primarily used by Apple.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Data::ICal::Entry::Alarm::Alarm object; sets its &quot;ACTION&quot; property to &quot;NONE&quot;.</p> <h3>mandatory_unique_properties</h3>
<p>In addition to &quot;action&quot; and &quot;trigger&quot; (see &quot;mandatory_unique_properties&quot; in Data::ICal::Entry::Alarm), uri alarms must also specify a value for &quot;uri&quot;.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
