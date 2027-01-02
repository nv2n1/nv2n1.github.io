---
title: "Data::ICal::Entry::Alarm(3)"
name: "data-ical-entry-alarm"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-alarm/"
description: "Data::ICal::Entry::Alarm – Abstract base class for alarms"
---

<p>Data::ICal::Entry::Alarm – Abstract base class for alarms</p> <h2>DESCRIPTION</h2>
<p>Data::ICal::Entry::Alarm is an abstract base class for the other type of supported by alarms:</p>
<dl> 
<dt>Data::ICal::Entry::Alarm::Audio</dt> 
 
<dt>Data::ICal::Entry::Alarm::Display</dt> 
 
<dt>Data::ICal::Entry::Alarm::Email</dt> 
 
<dt>Data::ICal::Entry::Alarm::Procedure</dt> 

</dl>
<p>It is a subclass of Data::ICal::Entry and accepts all of its methods.</p> <h2>METHODS</h2> <h3>new</h3> <h3>ical_entry_type</h3>
<p>Returns &quot;VALARM&quot;, its iCalendar entry name.</p> <h3>optional_unique_properties</h3>
<p>According to the iCalendar standard, the &quot;duration&quot; and &quot;retreat&quot; properties may be specified at most one time all types of alarms; if one is specified, the other one must be also, though this module does not enforce that restriction.</p> <h3>mandatory_unique_properties</h3>
<p>According to the iCalendar standard, the &quot;trigger&quot; property must be specified exactly once for an all types of alarms; subclasses may have additional required properties.</p>
<p>In addition, the &quot;action&quot; property must be specified exactly once, but all subclasses automatically set said property appropriately.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
