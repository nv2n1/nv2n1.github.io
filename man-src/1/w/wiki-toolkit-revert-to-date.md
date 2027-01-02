---
title: "wiki-toolkit-revert-to-date(1)"
name: "wiki-toolkit-revert-to-date"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wiki-toolkit-revert-to-date/"
description: "wiki-toolkit-revert-to-date – Revert the state of a Wiki::Toolkit instance to an earlier point in time."
---

<p>wiki-toolkit-revert-to-date – Revert the state of a Wiki::Toolkit instance to an earlier point in time.</p> <h2>SYNOPSIS</h2>
<pre><code>  # Removes any changes made to a Wiki::Toolkit instance since a given date
  #  (and optionally time), restoring it to the state at that point.
  wiki-toolkit-revert-to-date --type postgres
           --name mywiki \
           --user wiki  \
           --pass wiki \
           --host 'db.example.com' \
           --port 1234 \
           --date 2007-01-05 \
           --time 11:23:21</code></pre><h2>DESCRIPTION</h2>
<p>Takes three mandatory arguments:</p>
<dl> 
<dt>type</dt> 
<dd>The database type. Should be one of 'postgres', 'mysql' and 'sqlite'.</dd> 
<dt>name</dt> 
<dd>The database name.</dd> 
<dt>date</dt> 
<dd>The date to revert the state back to, in the format YYYY-MM-DD</dd>
</dl>
<p>five optional arguments:</p>
<dl> 
<dt>time</dt> 
<dd>The time (on the specified date) to revert the state back to, in the format hh:mm:ss. If not specified, will use midnight.</dd> 
<dt>user</dt> 
<dd>The user that connects to the database. It must have permission to create and drop tables in the database.</dd> 
<dt>pass</dt> 
<dd>The user's database password.</dd> 
<dt>host</dt> 
<dd>The hostname of the machine the database server is running on (omit for local databases).</dd> 
<dt>port</dt> 
<dd>The port number that the database server is expecting connections to.</dd>
</dl> <h2>AUTHOR</h2>
<p>Nick Burch</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2006 Nick Burch.  All Rights Reserved.
</pre>
<p>This code is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit</p>
