---
title: "DBIx::DataSource::Driver(3)"
name: "dbix-datasource-driver"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-datasource-driver/"
description: "DBIx::DataSource::Driver – Driver Writer's Guide and base class"
---

<p>DBIx::DataSource::Driver – Driver Writer's Guide and base class</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc DBIx::DataSource::Driver;
  or
  package DBIx::DataSource::FooBase;
  use DBIx::DataSource::Driver;
  @ISA = qw( DBIx::DataSource::Driver );</code></pre><h2>DESCRIPTION</h2>
<p>To implement a driver for your database:</p>
<p>1) If you can create a database with an SQL command through DBI/DBD, simply <br/> provide a parse_dsn class method which returns a list consisting of the <br/> *actual* data source to use in DBI-&gt;connect and the SQL.</p>

<pre>       package DBIx::DataSource::NewDatabase;
       use DBIx::DataSource::Driver;
       @ISA = qw( DBIx::DataSource::Driver );
       sub parse_dsn {
         my( $class, $action, $dsn ) = @_;
         # $action is `create' or `drop'
         # for example, if you parse parse $dsn for $database,
         # $sql = &quot;$action $database&quot;;
         # you can die on errors - it'll be caught
         ( $new_dsn, $sql );
       }
</pre>
<p>2) Otherwise, you'll need to write <b>create_database</b> and <b>drop_database</b> <br/> class methods.</p>

<pre>       package DBIx::DataSource::NewDatabase;
       sub create_database {
         my( $class, $dsn, $user, $pass ) = @_;
         # for success, return true
         # for failure, die (it'll be caught)
       }
       sub drop_database {
         my( $class, $dsn, $user, $pass ) = @_;
         # for success, return true
         # for failure, die (it'll be caught)
       }
</pre> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-datasource@420.am&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 Ivan Kohler Copyright (c) 2000 Mail Abuse Prevention System LLC All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>  <h2>SEE ALSO</h2>
<p>DBIx::DataSource, DBIx::DataSource::mysql, DBIx::DataSource::Pg, DBI</p>
