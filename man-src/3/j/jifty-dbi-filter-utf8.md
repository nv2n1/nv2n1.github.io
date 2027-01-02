---
title: "Jifty::DBI::Filter::utf8(3)"
name: "jifty-dbi-filter-utf8"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-utf8/"
description: "Jifty::DBI::Filter::utf8 – Jifty::DBI UTF-8 data filter"
---

<p>Jifty::DBI::Filter::utf8 – Jifty::DBI UTF-8 data filter</p> <h2>DESCRIPTION</h2>
<p>This filter allow you to check that you operate with valid UTF-8 data.</p>
<p>Usage as type specific filter is recommended.</p> <h2>METHODS</h2> <h3>encode</h3>
<p>Method always unset UTF-8 flag on the value, but if value doesn't have flag then method checks value for malformed UTF-8 data and stop on the first bad code.</p> <h3>decode</h3>
<p>Checks whether value is correct UTF-8 data or not and substitute all malformed data with the 0xFFFD code point.</p>
<p>Always set UTF-8 flag on the value.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter, perlunicode</p>
