---
title: "Jifty::DBI::Filter::Storable(3)"
name: "jifty-dbi-filter-storable"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-storable/"
description: "Jifty::DBI::Filter::Storable – Encodes arbitrary data using Storable"
---

<p>Jifty::DBI::Filter::Storable – Encodes arbitrary data using Storable</p> <h2>DESCRIPTION</h2>
<p>This filter allows you to store arbitrary Perl data structures in a column of type 'blob', using Storable to serialize them.</p> <h3>encode</h3>
<p>If value is defined, then encodes it using &quot;nfreeze&quot; in Storable. Does nothing if value is not defined.</p> <h3>decode</h3>
<p>If value is defined, then decodes it using &quot;thaw&quot; in Storable, otherwise does nothing.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter, Storable</p>
