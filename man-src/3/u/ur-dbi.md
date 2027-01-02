---
title: "UR::DBI(3)"
name: "ur-dbi"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-dbi/"
description: "UR::DBI – methods for interacting with a database."
---

<p>UR::DBI – methods for interacting with a database.</p> <h2>SYNOPSIS</h2>
<pre><code>    ##- use UR::DBI;
    UR::DBI-&gt;monitor_sql(1);
    my $dbh = UR::DBI-&gt;connect(...);</code></pre><h2>DESCRIPTION</h2>
<p>This module subclasses DBI, and provides a few extra methods useful when using a database.</p>  <h2>SEE ALSO</h2>
<p><b>UR</b>(3), <b>UR::DataSource::RDBMS</b>(3), <b>UR::Context</b>(3), <b>UR::Object</b>(3)</p>
