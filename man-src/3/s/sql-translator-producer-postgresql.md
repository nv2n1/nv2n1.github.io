---
title: "SQL::Translator::Producer::PostgreSQL(3)"
name: "sql-translator-producer-postgresql"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-postgresql/"
description: "SQL::Translator::Producer::PostgreSQL – PostgreSQL producer for SQL::Translator"
---

<p>SQL::Translator::Producer::PostgreSQL – PostgreSQL producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  my $t = SQL::Translator-&gt;new( parser =&gt; '...', producer =&gt; 'PostgreSQL' );
  $t-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>Creates a DDL suitable for PostgreSQL. Very heavily based on the Oracle producer.</p>
<p>Now handles PostGIS Geometry and Geography data types on table definitions. Does not yet support PostGIS Views.</p> <h3>Producer Args</h3>
<p>You can change the global behavior of the producer by passing the following options to the &quot;producer_args&quot; attribute of &quot;SQL::Translator&quot;.</p>
<dl> 
<dt>postgres_version</dt> 
<dd>The version of postgres to generate DDL for. Turns on features only available in later versions. The following features are supported</dd>
</dl> <dl> 
<dt>IF EXISTS</dt> 
<dd>If your postgres_version is higher than 8.003 (I should hope it is by now), then the DDL generated for dropping objects in the database will contain IF EXISTS.</dd>
</dl> 
<dl> 
<dt>attach_comments</dt> 
<dd>Generates table and column comments via the COMMENT command rather than as a comment in the DDL. You could then look it up with \dt+ or \d+ (for tables and columns respectively) in psql. The comment is dollar quoted with $comment$ so you can include ' in it. Just to clarify: you get this  <pre>    CREATE TABLE foo ...;
    COMMENT on TABLE foo IS $comment$hi there$comment$;
    </pre> <p>instead of this</p>  <pre>    -- comment
    CREAT TABLE foo ...;
    </pre> </dd>
</dl> <h3>Extra args</h3>
<p>Various schema types support various options via the &quot;extra&quot; attribute.</p>
<dl> 
<dt>Tables</dt> 

</dl> <dl> 
<dt>temporary</dt> 
<dd>Produces a temporary table.</dd>
</dl> 
<dl> 
<dt>Views</dt> 

</dl> <dl> 
<dt>temporary</dt> 
<dd>Produces a temporary view.</dd> 
<dt>materialized</dt> 
<dd>Produces a materialized view.</dd>
</dl> 
<dl> 
<dt>Fields</dt> 

</dl> <dl> 
<dt>list, custom_type_name</dt> 
<dd>For enum types, list is the list of valid values, and custom_type_name is the name that the type should have. Defaults to $table_$field_type.</dd> 
<dt>geometry_type, srid, dimensions, geography_type</dt> 
<dd>Fields for use with PostGIS types.</dd>
</dl>  <h2>PostgreSQL Create Table Syntax</h2>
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
    EXCLUDE [USING acc_method] (expression) [INCLUDE (column [, ...])] [WHERE (predicate)]
    FOREIGN KEY ( column_name [, ... ] ) REFERENCES reftable [ ( refcolumn [, ... ] ) ]
      [ MATCH FULL | MATCH PARTIAL ] [ ON DELETE action ] [ ON UPDATE action ] }
  [ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ]
</pre> <h2>Create Index Syntax</h2>
<pre>  CREATE [ UNIQUE ] INDEX index_name ON table
      [ USING acc_method ] ( column [ ops_name ] [, ...] )
      [ INCLUDE  ( column [, ...] ) ]
      [ WHERE predicate ]
  CREATE [ UNIQUE ] INDEX index_name ON table
      [ USING acc_method ] ( func_name( column [, ... ]) [ ops_name ] )
      [ WHERE predicate ]
</pre> <h2>SEE ALSO</h2>
<p>SQL::Translator, SQL::Translator::Producer::Oracle.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
