---
title: "DBIx::DBSchema::ForeignKey(3)"
name: "dbix-dbschema-foreignkey"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-foreignkey/"
description: "DBIx::DBSchema::ForeignKey – Foreign key objects"
---

<p>DBIx::DBSchema::ForeignKey – Foreign key objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::DBSchema::ForeignKey;
  $foreign_key = new DBIx::DBSchema::ForeignKey (
    { 'columns' =&gt; [ 'column_name' ],
      'table'   =&gt; 'foreign_table',
    }
  );
  $foreign_key = new DBIx::DBSchema::ForeignKey (
    {
      'constraint' =&gt; 'constraint_name',
      'columns'    =&gt; [ 'column_name', 'column2' ],
      'table'      =&gt; 'foreign_table',
      'references' =&gt; [ 'foreign_column', 'foreign_column2' ],
      'match'      =&gt; 'MATCH FULL', # or MATCH SIMPLE
      'on_delete'  =&gt; 'NO ACTION', # on clauses: NO ACTION / RESTRICT /
      'on_update'  =&gt; 'RESTRICT',  #           CASCADE / SET NULL / SET DEFAULT
    }
  );</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::DBSchema::ForeignKey objects represent a foreign key.</p> <h2>METHODS</h2>
<dl> 
<dt>new HASHREF | OPTION, VALUE, ...</dt> 
<dd>Creates a new DBIx::DBschema::ForeignKey object. <p>Accepts either a hashref or a list of options and values.</p> <p>Options are:</p> </dd>
</dl> <dl> 
<dt>constraint - constraint name</dt> 
 
<dt>columns - List reference of column names</dt> 
 
<dt>table - Foreign table name</dt> 
 
<dt>references - List reference of column names in foreign table</dt> 
 
<dt>match -</dt> 
 
<dt>on_delete -</dt> 
 
<dt>on_update -</dt> 

</dl> 
<dl> 
<dt>constraint [ CONSTRAINT_NAME ]</dt> 
<dd>Returns or sets the constraint name</dd> 
<dt>table [ TABLE_NAME ]</dt> 
<dd>Returns or sets the foreign table name</dd> 
<dt>columns [ LISTREF ]</dt> 
<dd>Returns or sets the columns.</dd> 
<dt>columns_sql</dt> 
<dd>Returns a comma-joined list of columns, suitable for an SQL statement.</dd> 
<dt>references [ LISTREF ]</dt> 
<dd>Returns or sets the referenced columns.</dd> 
<dt>references_sql</dt> 
<dd>Returns a comma-joined list of referenced columns, suitable for an SQL statement.</dd> 
<dt>match [ TABLE_NAME ]</dt> 
<dd>Returns or sets the MATCH clause</dd> 
<dt>on_delete [ ACTION ]</dt> 
<dd>Returns or sets the ON DELETE clause</dd> 
<dt>on_update [ ACTION ]</dt> 
<dd>Returns or sets the ON UPDATE clause</dd> 
<dt>sql_foreign_key</dt> 
<dd>Returns an SQL FOREIGN KEY statement.</dd> 
<dt>cmp OTHER_INDEX_OBJECT</dt> 
<dd>Compares this object to another supplied object. Returns true if they are have the same table, columns and references.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;</p>
<p>Copyright (c) 2013 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>Should give in and Mo or Moo.</p> <h2>SEE ALSO</h2>
<p>DBIx::DBSchema::Table, DBIx::DBSchema, DBI</p>
