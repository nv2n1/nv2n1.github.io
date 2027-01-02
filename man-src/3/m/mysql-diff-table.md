---
title: "MySQL::Diff::Table(3)"
name: "mysql-diff-table"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql-diff-table/"
description: "MySQL::Diff::Table – Table Definition Class"
---

<p>MySQL::Diff::Table – Table Definition Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use MySQL::Diff::Table
  my $db = MySQL::Diff::Database-&gt;new(%options);
  my $def           = $db-&gt;def();
  my $name          = $db-&gt;name();
  my $field         = $db-&gt;field();
  my $fields        = $db-&gt;fields();                # %$fields
  my $primary_key   = $db-&gt;primary_key();
  my $indices       = $db-&gt;indices();               # %$indices
  my $options       = $db-&gt;options();
  my $isfield       = $db-&gt;isa_field($field);
  my $isprimary     = $db-&gt;isa_primary($field);
  my $isindex       = $db-&gt;isa_index($field);
  my $isunique      = $db-&gt;is_unique($field);
  my $isfulltext    = $db-&gt;is_fulltext($field);</code></pre><h2>DESCRIPTION</h2>
<p>Parses a table definition into component parts.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt>new( %options )</dt> 
<dd>Instantiate the objects, providing the command line options for database access and process requirements.</dd>
</dl> <h3>Public Methods</h3>
<p>Fuller documentation will appear here in time :)</p>
<ul> <li>def <p>Returns the table definition as a string.</p> </li> <li>name <p>Returns the name of the current table.</p> </li> <li>field <p>Returns the current field definition of the given field.</p> </li> <li>fields <p>Returns an array reference to a list of fields.</p> </li> <li>primary_key <p>Returns a hash reference to fields used as primary key fields.</p> </li> <li>indices <p>Returns a hash reference to fields used as index fields.</p> </li> <li>options <p>Returns the additional options added to the table definition.</p> </li> <li>isa_field <p>Returns 1 if given field is used in the current table definition, otherwise returns 0.</p> </li> <li>isa_primary <p>Returns 1 if given field is defined as a primary key, otherwise returns 0.</p> </li> <li>isa_index <p>Returns 1 if given field is used as an index field, otherwise returns 0.</p> </li> <li>is_unique <p>Returns 1 if given field is used as unique index field, otherwise returns 0.</p> </li> <li>is_fulltext <p>Returns 1 if given field is used as fulltext index field, otherwise returns 0.</p> </li> <li>is_auto_inc <p>Returns 1 if given field is defined as an auto increment field, otherwise returns 0.</p> </li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2000-2016 Adam Spiers. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>mysqldiff, MySQL::Diff, MySQL::Diff::Database, MySQL::Diff::Utils</p> <h2>AUTHOR</h2>
<p>Adam Spiers &lt;mysqldiff@adamspiers.org&gt;</p>
