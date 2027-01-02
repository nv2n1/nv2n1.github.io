---
title: "DBIx::DataSource::Pg(3)"
name: "dbix-datasource-pg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-datasource-pg/"
description: "DBIx::DataSource::Pg – PostgreSQL driver for DBIx::DataSource"
---

<p>DBIx::DataSource::Pg – PostgreSQL driver for DBIx::DataSource</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::DataSource;
  use DBIx::DataSource qw( create_database drop_database );
  create_database( "dbi:Pg:dbname=$dbname", $username, $password )
    or warn $DBIx::DataSource::errstr;
  create_database( "dbi:Pg:dbname=$dbname;host=$host;port=$port",
                   $username, $password )
    or warn $DBIx::DataSource::errstr;
  drop_database( "dbi:Pg:dbname=$dbname", $username, $password )
    or warn $DBIx::DataSource::errstr;
  drop_database( "dbi:Pg:dbname=$dbname;host=$host;port=$port",
                  $username, $password )
    or warn $DBIx::DataSource::errstr;</code></pre><h2>DESCRIPTION</h2>
<p>This is the PostgreSQL driver for DBIx::DataSource.</p> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-datasource@420.am&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 Ivan Kohler Copyright (c) 2000 Mail Abuse Prevention System LLC All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>  <h2>SEE ALSO</h2>
<p>DBIx::DataSource::Driver, DBIx::DataSource, DBD::Pg, DBI</p>
