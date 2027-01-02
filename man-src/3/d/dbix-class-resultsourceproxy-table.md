---
title: "DBIx::Class::ResultSourceProxy::Table(3)"
name: "dbix-class-resultsourceproxy-table"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultsourceproxy-table/"
description: "DBIx::Class::ResultSourceProxy::Table – provides a classdata table object and method proxies"
---

<p>DBIx::Class::ResultSourceProxy::Table – provides a classdata table object and method proxies</p> <h2>SYNOPSIS</h2>
<pre><code>  __PACKAGE__-&gt;table('cd');
  __PACKAGE__-&gt;add_columns(qw/cdid artist title year/);
  __PACKAGE__-&gt;set_primary_key('cdid');</code></pre><h2>METHODS</h2> <h3>add_columns</h3>
<pre>  __PACKAGE__-&gt;add_columns(qw/cdid artist title year/);
</pre>
<p>Adds columns to the current class and creates accessors for them.</p> <h3>table</h3>
<pre>  __PACKAGE__-&gt;table('tbl_name');
</pre>
<p>Gets or sets the table name.</p> <h3>table_class</h3>
<pre>  __PACKAGE__-&gt;table_class('DBIx::Class::ResultSource::Table');
</pre>
<p>Gets or sets the table class used for construction and validation.</p> <h3>has_column</h3>
<pre>  if ($obj-&gt;has_column($col)) { ... }
</pre>
<p>Returns 1 if the class has a column of this name, 0 otherwise.</p> <h3>column_info</h3>
<pre>  my $info = $obj-&gt;column_info($col);
</pre>
<p>Returns the column metadata hashref for a column. For a description of the various types of column data in this hashref, see &quot;add_column&quot; in DBIx::Class::ResultSource</p> <h3>columns</h3>
<pre>  my @column_names = $obj-&gt;columns;
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
