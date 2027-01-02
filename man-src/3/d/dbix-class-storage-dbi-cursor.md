---
title: "DBIx::Class::Storage::DBI::Cursor(3)"
name: "dbix-class-storage-dbi-cursor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-cursor/"
description: "DBIx::Class::Storage::DBI::Cursor – Object representing a query cursor on a resultset."
---

<p>DBIx::Class::Storage::DBI::Cursor – Object representing a query cursor on a resultset.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $cursor = $schema-&gt;resultset('CD')-&gt;cursor();
  # raw values off the database handle in resultset columns/select order
  my @next_cd_column_values = $cursor-&gt;next;
  # list of all raw values as arrayrefs
  my @all_cds_column_values = $cursor-&gt;all;</code></pre><h2>DESCRIPTION</h2>
<p>A Cursor represents a query cursor on a DBIx::Class::ResultSet object. It allows for traversing the result set with &quot;next&quot;, retrieving all results with &quot;all&quot; and resetting the cursor with &quot;reset&quot;.</p>
<p>Usually, you would use the cursor methods built into DBIx::Class::ResultSet to traverse it. See &quot;next&quot; in DBIx::Class::ResultSet, &quot;reset&quot; in DBIx::Class::ResultSet and &quot;all&quot; in DBIx::Class::ResultSet for more information.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a new DBIx::Class::Storage::DBI::Cursor object.</p> <h3>next</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: \@row_columns</dt> 

</dl>
<p>Advances the cursor to the next row and returns an array of column values (the result of &quot;fetchrow_array&quot; in DBI method).</p> <h3>all</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: \@row_columns+</dt> 

</dl>
<p>Returns a list of arrayrefs of column values for all rows in the DBIx::Class::ResultSet.</p> <h3>reset</h3>
<p>Resets the cursor to the beginning of the DBIx::Class::ResultSet.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
