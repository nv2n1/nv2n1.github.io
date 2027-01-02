---
title: "Rose::DB::Object::Metadata::Column::Pg::Bytea(3)"
name: "rose-db-object-metadata-column-pg-bytea"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column-pg-bytea/"
description: "Rose::DB::Object::Metadata::Column::Pg::Bytea – PostgreSQL BYTEA column metadata."
---

<p>Rose::DB::Object::Metadata::Column::Pg::Bytea – PostgreSQL BYTEA column metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Column::Pg::Bytea;
  $col = Rose::DB::Object::Metadata::Column::Pg::Bytea-&gt;new(...);
  $col-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for BYTEA columns in a PostgreSQL database. Column metadata objects store information about columns (data type, size, etc.) and are responsible for creating object methods that manipulate column values. See the PostgreSQL documentation for more information on the BYTEA data type.</p>
<p>&lt;http://www.postgresql.org/docs/8.1/interactive/datatype-binary.html&gt;</p>
<p>This class inherits from Rose::DB::Object::Metadata::Column. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Column documentation for more information.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, ...</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, ...</dd> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, ...</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Column documentation for an explanation of this method map.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>type</b></dt> 
<dd>Returns &quot;bytea&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
