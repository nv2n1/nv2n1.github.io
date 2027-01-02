---
title: "DBIx::DataSource::mysql(3)"
name: "dbix-datasource-mysql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-datasource-mysql/"
description: "DBIx::DataSource::mysql – MySQL driver for DBIx::DataSource"
---

<p>DBIx::DataSource::mysql – MySQL driver for DBIx::DataSource</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::DataSource;
  use DBIx::DataSource qw( create_database drop_database );
  create_database( "dbi:mysql:$database", $username, $password )
    or warn $DBIx::DataSource::errstr;
  create_database( "dbi:mysql:database=$database;host=$hostname;port=$port",
                   $username, $password )
    or warn $DBIx::DataSource::errstr;
  drop_database( "dbi:mysql:$database", $username, $password )
    or warn $DBIx::DataSource::errstr;
  drop_database( "dbi:mysql:database=$database;host=$hostname;port=$port",
                  $username, $password )
    or warn $DBIx::DataSource::errstr;</code></pre><h2>DESCRIPTION</h2>
<p>This is the MySQL driver for DBIx::DataSource.</p> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-datasource@420.am&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 Ivan Kohler Copyright (c) 2000 Mail Abuse Prevention System LLC All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>  <h2>SEE ALSO</h2>
<p>DBIx::DataSource::Driver, DBIx::DataSource, DBD::mysql, DBI</p>
