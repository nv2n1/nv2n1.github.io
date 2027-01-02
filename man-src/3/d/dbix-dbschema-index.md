---
title: "DBIx::DBSchema::Index(3)"
name: "dbix-dbschema-index"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbschema-index/"
description: "DBIx::DBSchema::Index – Index objects"
---

<p>DBIx::DBSchema::Index – Index objects</p> <h2>SYNOPSYS</h2>
<pre>  use DBIx::DBSchema::Index;
  $index = new DBIx::DBSchema::Index (
    {
    }
  );
</pre> <h2>DESCRIPTION</h2>
<p>DBIx::DBSchema::Index objects represent a unique or non-unique database index.</p> <h2>METHODS</h2>
<dl> 
<dt>new HASHREF | OPTION, VALUE, ...</dt> 
<dd>Creates a new DBIx::DBschema::Index object. <p>Accepts either a hashref or a list of options and values.</p> <p>Options are:</p> </dd>
</dl> <dl> 
<dt>name - Index name</dt> 
 
<dt>using - Optional index method</dt> 
 
<dt>unique - Boolean indicating whether or not this is a unique index.</dt> 
 
<dt>columns - List reference of column names (or expressions)</dt> 

</dl> 
<dl> 
<dt>name [ INDEX_NAME ]</dt> 
<dd>Returns or sets the index name.</dd> 
<dt>using [ INDEX_METHOD ]</dt> 
<dd>Returns or sets the optional index method.</dd> 
<dt>unique [ BOOL ]</dt> 
<dd>Returns or sets the unique flag.</dd> 
<dt>columns [ LISTREF ]</dt> 
<dd>Returns or sets the indexed columns (or expressions).</dd> 
<dt>columns_sql</dt> 
<dd>Returns a comma-joined list of columns, suitable for an SQL statement.</dd> 
<dt>sql_create_index TABLENAME</dt> 
<dd>Returns an SQL statment to create this index on the specified table.</dd> 
<dt>cmp OTHER_INDEX_OBJECT</dt> 
<dd>Compares this object to another supplied object. Returns true if they are identical, or false otherwise.</dd> 
<dt>cmp_noname OTHER_INDEX_OBJECT</dt> 
<dd>Compares this object to another supplied object. Returns true if they are identical, disregarding index name, or false otherwise.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ivan Kohler &lt;ivan-dbix-dbschema@420.am&gt;</p>
<p>Copyright (c) 2007 Ivan Kohler Copyright (c) 2007 Freeside Internet Services, Inc. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>Is there any situation in which sql_create_index needs to return a list of multiple statements?</p> <h2>SEE ALSO</h2>
<p>DBIx::DBSchema::Table, DBIx::DBSchema, DBI</p>
