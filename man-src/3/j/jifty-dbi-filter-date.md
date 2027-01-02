---
title: "Jifty::DBI::Filter::Date(3)"
name: "jifty-dbi-filter-date"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-date/"
description: "Jifty::DBI::Filter::Date – DateTime object wrapper around date columns"
---

<p>Jifty::DBI::Filter::Date – DateTime object wrapper around date columns</p> <h2>DESCRIPTION</h2>
<p>This filter allow you to work with DateTime objects that represent &quot;Dates&quot;, store everything in the database in GMT and not hurt yourself badly when you pull them out and put them in repeatedly.</p> <h3>encode</h3>
<p>If value is a DateTime object then move it into a &quot;floating&quot; timezone and expand it into ISO 8601 format &quot;YYYY-MM-DD&quot;. By storing it in the database as a floating timezone, it doesn't matter if the user's desired timezone changes between lookups</p>
<p>Does nothing if value is not defined or is a string.</p> <h3>decode</h3>
<p>If we're loading something from a column that doesn't specify times, then it's loaded into a floating timezone.</p>
<p>If value is defined then converts it into DateTime object otherwise do nothing.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter, DateTime</p>
