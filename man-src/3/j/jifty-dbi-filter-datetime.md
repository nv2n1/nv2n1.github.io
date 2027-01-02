---
title: "Jifty::DBI::Filter::DateTime(3)"
name: "jifty-dbi-filter-datetime"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-datetime/"
description: "Jifty::DBI::Filter::DateTime – DateTime object wrapper around date columns"
---

<p>Jifty::DBI::Filter::DateTime – DateTime object wrapper around date columns</p> <h2>DESCRIPTION</h2>
<p>This filter allow you to work with DateTime objects instead of plain text dates. If the column type is &quot;date&quot;, then the hour, minute, and second information is discarded when encoding.</p>
<p>Both input and output will always be coerced into UTC (or, in the case of Dates, the Floating timezone) for consistency.</p> <h3>formatter</h3>
<p>This is an instance of the DateTime::Format object used for inflating the string in the database to a DateTime object. By default it is a DateTime::Format::Strptime object that uses the &quot;_strptime&quot; method as its pattern.</p>
<p>You can use the _formatter classdata storage as a cache so you don't need to re-instantiate your format object every &quot;decode&quot;.</p> <h3>encode</h3>
<p>If value is DateTime object then converts it into ISO format &quot;YYYY-MM-DD hh:mm:ss&quot;. Does nothing if value is not defined.</p>
<p>Sets the value to undef if the value is a string and doesn't match an ISO date (at least).</p> <h3>decode</h3>
<p>If value is defined then converts it into DateTime object otherwise do nothing.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter, DateTime</p>
