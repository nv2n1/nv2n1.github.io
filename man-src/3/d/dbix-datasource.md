---
title: "DBIx::DataSource(3)"
name: "dbix-datasource"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-datasource/"
description: "DBIx::DataSource – Database-independant create and drop functions"
---

<p>DBIx::DataSource – Database-independant create and drop functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::DataSource qw( create_database drop_database );
  create_database( $data_source, $username, $password )
    or warn $DBIx::DataSource::errstr;
  drop_database( $data_source, $username, $password )
    or warn $DBIx::DataSource::errstr;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements create_database and drop_database functions for databases. It aims to provide a common interface to database creation and deletion regardless of the actual database being used.</p>
<p>Currently supported databases are MySQL and PostgreSQL. Assistance adding support for other databases is welcomed and relatively simple - see DBIx::DataSource::Driver.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>create_database DATA_SOURCE USERNAME PASSWORD</dt> 
<dd>Create the database specified by the given DBI data source.</dd> 
<dt>drop_database DATA_SOURCE</dt> 
<dd>Drop the database specified by the given DBI data source.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-datasource@420.am&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 Ivan Kohler Copyright (c) 2000 Mail Abuse Prevention System LLC All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>If DBI data sources were objects, these functions would be methods.</p> <h2>SEE ALSO</h2>
<p>DBIx::DataSource::Driver, DBIx::DataSource::mysql, DBIx::DataSource::Pg, DBI</p>
