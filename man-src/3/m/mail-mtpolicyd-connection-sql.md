---
title: "Mail::MtPolicyd::Connection::Sql(3)"
name: "mail-mtpolicyd-connection-sql"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-connection-sql/"
description: "Mail::MtPolicyd::Connection::Sql – Connection pool sql connection object"
---

<p>Mail::MtPolicyd::Connection::Sql – Connection pool sql connection object</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  &lt;Connection db&gt;
    module = "Sql"
    # see perldoc DBI for syntax of dsn connection string
    dsn = "dbi:SQLite:dbname=/var/lib/mtpolicyd/mtpolicyd.sqlite"
    # user = "mtpolicyd"
    # user = "secret"
  &lt;/Connection&gt;</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt>dsn (required)</dt> 
<dd>A perl DBI connection string. <p>Examples:</p>  <pre>  dbi:SQLite:dbname=/var/lib/mtpolicyd/mtpolicyd.sqlite
  dbi:SQLite::memory:
  DBI:mysql:database=test;host=localhost
    </pre> <p>see DBI</p> </dd> 
<dt>user (default: '')</dt> 
<dd>A username if required for connection.</dd> 
<dt>password (default: '')</dt> 
<dd>A password if required for user/connection.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
