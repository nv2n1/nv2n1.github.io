---
title: "SQL::Translator::Producer::Sybase(3)"
name: "sql-translator-producer-sybase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-sybase/"
description: "SQL::Translator::Producer::Sybase – Sybase producer for SQL::Translator"
---

<p>SQL::Translator::Producer::Sybase – Sybase producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new( parser =&gt; '...', producer =&gt; 'Sybase' );
  $t-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>This module will produce text output of the schema suitable for Sybase.</p> <h2>Sybase Create Table Syntax</h2>
<pre>  CREATE [ [ LOCAL ] { TEMPORARY | TEMP } ] TABLE table_name (
      { column_name data_type [ DEFAULT default_expr ] [ column_constraint [, ... ] ]
      | table_constraint }  [, ... ]
  )
  [ INHERITS ( parent_table [, ... ] ) ]
  [ WITH OIDS | WITHOUT OIDS ]
</pre>
<p>where column_constraint is:</p>

<pre>  [ CONSTRAINT constraint_name ]
  { NOT NULL | NULL | UNIQUE | PRIMARY KEY |
    CHECK (expression) |
    REFERENCES reftable [ ( refcolumn ) ] [ MATCH FULL | MATCH PARTIAL ]
      [ ON DELETE action ] [ ON UPDATE action ] }
  [ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ]
</pre>
<p>and table_constraint is:</p>

<pre>  [ CONSTRAINT constraint_name ]
  { UNIQUE ( column_name [, ... ] ) |
    PRIMARY KEY ( column_name [, ... ] ) |
    CHECK ( expression ) |
    FOREIGN KEY ( column_name [, ... ] ) REFERENCES reftable [ ( refcolumn [, ... ] ) ]
      [ MATCH FULL | MATCH PARTIAL ] [ ON DELETE action ] [ ON UPDATE action ] }
  [ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ]
</pre> <h2>Create Index Syntax</h2>
<pre>  CREATE [ UNIQUE ] INDEX index_name ON table
      [ USING acc_method ] ( column [ ops_name ] [, ...] )
      [ WHERE predicate ]
  CREATE [ UNIQUE ] INDEX index_name ON table
      [ USING acc_method ] ( func_name( column [, ... ]) [ ops_name ] )
      [ WHERE predicate ]
</pre> <h2>SEE ALSO</h2>
<p>SQL::Translator.</p> <h2>AUTHORS</h2>
<p>Sam Angiuoli &lt;angiuoli@users.sourceforge.net&gt;, Paul Harrington &lt;harringp@deshaw.com&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
