---
title: "Jifty::DBI::Filter::Boolean(3)"
name: "jifty-dbi-filter-boolean"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-filter-boolean/"
description: "Jifty::DBI::Filter::Boolean – Encodes booleans"
---

<p>Jifty::DBI::Filter::Boolean – Encodes booleans</p> <h2>DESCRIPTION</h2> <h3>decode</h3>
<p>Transform the value into 1 or 0 so Perl's concept of the value agrees with the database's concept of the value. (For example, 't' and 'f' might be used in the database, but 'f' is true in Perl)</p> <h3>encode</h3>
<p>Transform the value to the canonical true or false value as expected by the database.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter</p>
