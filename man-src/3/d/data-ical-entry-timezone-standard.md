---
title: "Data::ICal::Entry::TimeZone::Standard(3)"
name: "data-ical-entry-timezone-standard"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-ical-entry-timezone-standard/"
description: "Data::ICal::Entry::TimeZone::Standard – Represents a Standard Time base offset from UTC for parent TimeZone"
---

<p>Data::ICal::Entry::TimeZone::Standard – Represents a Standard Time base offset from UTC for parent TimeZone</p> <h2>DESCRIPTION</h2>
<p>A time zone is unambiguously defined by the set of time measurement rules determined by the governing body for a given geographic area. These rules describe at a minimum the base offset from UTC for the time zone, often referred to as the Standard Time offset. Many locations adjust their Standard Time forward or backward by one hour, in order to accommodate seasonal changes in number of daylight hours, often referred to as Daylight Saving Time. Some locations adjust their time by a fraction of an hour. Standard Time is also known as Winter Time. Daylight Saving Time is also known as Advanced Time, Summer Time, or Legal Time in certain countries. The following table shows the changes in time zone rules in effect for New York City starting from 1967. Each line represents a description or rule for a particular observance.</p>

<pre>     Effective Observance Rule
     Date       (Date/Time)             Offset  Abbreviation
     1967-*     last Sun in Oct, 02:00  -0500   EST
     1967-1973  last Sun in Apr, 02:00  -0400   EDT
     1974-1974  Jan 6,  02:00           -0400   EDT
     1975-1975  Feb 23, 02:00           -0400   EDT
     1976-1986  last Sun in Apr, 02:00  -0400   EDT
     1987-*     first Sun in Apr, 02:00 -0400   EDT
</pre>
<p>Note: The specification of a global time zone registry is not addressed by this document and is left for future study. However, implementers may find the Olson time zone database [TZ] a useful reference. It is an informal, public-domain collection of time zone information, which is currently being maintained by volunteer Internet participants, and is used in several operating systems. This database contains current and historical time zone information for a wide variety of locations around the globe; it provides a time zone identifier for every unique time zone rule set in actual use since 1970, with historical data going back to the introduction of standard time.</p> <h2>METHODS</h2> <h3>ical_entry_type</h3>
<p>Returns &quot;STANDARD&quot;, its iCalendar entry name.</p> <h3>mandatory_unique_properties</h3>
<p>According to the iCalendar standard, the following properties must be specified exactly one time in a standard time declaration:</p>

<pre>        dtstart  tzoffsetto  tzoffsetfrom
</pre> <h3>optional_repeatable_properties</h3>
<p>According to the iCalendar standard, the following properties may be specified any number of times for a standard time declaration:</p>

<pre>        comment  rdate  rrule  tzname
</pre> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2020, Best Practical Solutions, LLC. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
