---
title: "Data::ICal::Entry::Alarm::None(3)"
name: "data-ical-entry-alarm-none"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-alarm-none/"
description: "Data::ICal::Entry::Alarm::None – Represents an default no-op alarm"
---

<p>Data::ICal::Entry::Alarm::None – Represents an default no-op alarm</p> <h2>SYNOPSIS</h2>
<pre><code>    my $valarm = Data::ICal::Entry::Alarm::None-&gt;new();
    $vevent-&gt;add_entry($valarm);</code></pre><h2>DESCRIPTION</h2>
<p>A Data::ICal::Entry::Alarm::None object represents a default alarm that does nothing; this is different from a lack of alarm, because clients may be expected to &quot;override&quot; any default alarm present in calendar data with the current value retrieved from the server. This class is a subclass of Data::ICal::Entry::Alarm and accepts all of its methods.</p>
<p>This element is not included in the official iCal RFC, but is rather an unaccepted draft standard; see &lt;https://tools.ietf.org/html/draft-daboo-valarm-extensions-04#section-11&gt; <b>Its interoperability and support is thus limited.</b> This is alarm type is primarily used by Apple.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Data::ICal::Entry::Alarm::None object; sets its &quot;ACTION&quot; property to &quot;NONE&quot;.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
