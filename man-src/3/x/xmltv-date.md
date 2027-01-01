---
title: "XMLTV::Date(3)"
name: "xmltv-date"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-date/"
description: "XMLTV::Date – Date parsing routines for the xmltv package"
---

<p>XMLTV::Date – Date parsing routines for the xmltv package</p> <h2>SEE ALSO</h2>
<p>Date::Manip</p> <h2>parse_date()</h2>
<p>Wrapper for Date::Manip::ParseDate() that does two things: firstly, if the year is not specified it chooses between last year, this year and next year depending on which date would be closest to now. (If only one of those dates is valid, for example because day-of-week is specified, then the valid one is chosen; if the time can only be parsed without adding an explicit year then that is chosen.) Secondly, an exception is thrown if the date cannot be parsed.</p>
<p>Argument is a single string.</p> <h2>time_xmltv_to_iso()</h2>
<p>Converts a XMLTV time e.g. &quot;20140412090000 +0300&quot; to ISO format i.e. &quot;2014-04-12T09:00:00.000+03:00&quot;</p>
<p>Argument is string time to convert.</p> <h2>time_iso_to_xmltv()</h2>
<p>Converts an ISO time e.g. &quot;2014-04-12T09:00:00.000+03:00&quot; to XMLTV format, i.e. &quot;20140412090000 +0300&quot;</p>
<p>Argument is string time to convert.</p> <h2>time_xmltv_to_epoch()</h2>
<p>Converts a XMLTV time e.g. &quot;20140412090000 +0300&quot; to seconds since the epoch</p>
<p>(uses POSIX::mktime rather than Date::Manip to avoid issues with the latter)</p>
<p>Alternatively you could use DateTime::Format::XMLTV on CPAN</p>
<p>Argument is string time to convert. Optional 2nd argument: set to 1 ignore the tz offset in the calculation</p> <h2>time_iso_to_epoch()</h2>
<p>Converts an iso time (e.g. &quot;2014-04-12T09:00:00.000+03:00&quot;) to epoch time</p>
<p>(uses POSIX::mktime rather than Date::Manip to avoid issues with the latter)</p>
<p>Alternatively you could use DateTime::Format::XMLTV on CPAN</p>
<p>Argument is string time to convert. Optional 2nd argument: set to 1 ignore the tz offset in the calculation</p>
