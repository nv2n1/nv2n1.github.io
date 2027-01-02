---
title: "MySQL::Diff::Database(3)"
name: "mysql-diff-database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql-diff-database/"
description: "MySQL::Diff::Database – Database Definition Class"
---

<p>MySQL::Diff::Database – Database Definition Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use MySQL::Diff::Database;
  my $db = MySQL::Diff::Database-&gt;new(%options);
  my $source    = $db-&gt;source_type();
  my $summary   = $db-&gt;summary();
  my $name      = $db-&gt;name();
  my @tables    = $db-&gt;tables();
  my $table_def = $db-&gt;table_by_name($table);
  my @dbs = MySQL::Diff::Database::available_dbs();</code></pre><h2>DESCRIPTION</h2>
<p>Parses a database definition into component parts.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt>new( %options )</dt> 
<dd>Instantiate the objects, providing the command line options for database access and process requirements.</dd>
</dl> <h3>Public Methods</h3>
<ul> <li><b>source_type()</b> <p>Returns 'file' if the data source is a text file, and 'db' if connected directly to a database.</p> </li> <li><b>summary()</b> <p>Provides a summary of the database.</p> </li> <li><b>name()</b> <p>Returns the name of the database.</p> </li> <li><b>tables()</b> <p>Returns a list of tables for the current database.</p> </li> <li>table_by_name( $name ) <p>Returns the table definition (see MySQL::Diff::Table) for the given table.</p> </li>
</ul> <h2>FUNCTIONS</h2> <h3>Public Functions</h3>
<dl> 
<dt>•</dt> 
<dd><b>available_dbs()</b> <p>Returns a list of the available databases.</p> <p>Note that is used as a function call, not a method call.</p> </dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2000-2016 Adam Spiers. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>mysqldiff, MySQL::Diff, MySQL::Diff::Table, MySQL::Diff::Utils</p> <h2>AUTHOR</h2>
<p>Adam Spiers &lt;mysqldiff@adamspiers.org&gt;</p>
