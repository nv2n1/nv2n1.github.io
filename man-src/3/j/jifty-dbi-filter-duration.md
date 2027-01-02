---
title: "Jifty::DBI::Filter::Duration(3)"
name: "jifty-dbi-filter-duration"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-duration/"
description: "Jifty::DBI::Filter::Duration – Encodes time durations"
---

<p>Jifty::DBI::Filter::Duration – Encodes time durations</p> <h2>DESCRIPTION</h2> <h3>encode</h3>
<p>If value is defined, then encode it using &quot;parse_duration&quot; in Time::Duration::Parse, otherwise do nothing. If the value can't be parsed, then set it to undef.</p> <h3>decode</h3>
<p>If value is defined, then decode it using &quot;duration_exact&quot; in Time::Duration and &quot;concise&quot; in Time::Duration, otherwise do nothing.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter, Time::Duration, Time::Duration::Parse</p>
