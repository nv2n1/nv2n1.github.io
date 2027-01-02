---
title: "Rose::DB::Object::Metadata::Column::Pg::Chkpass(3)"
name: "rose-db-object-metadata-column-pg-chkpass"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column-pg-chkpass/"
description: "Rose::DB::Object::Metadata::Column::Pg::Chkpass – PostgreSQL CHKPASS column metadata."
---

<p>Rose::DB::Object::Metadata::Column::Pg::Chkpass – PostgreSQL CHKPASS column metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Column::Pg::Chkpass;
  $col = Rose::DB::Object::Metadata::Column::Pg::Chkpass-&gt;new(...);
  $col-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for CHKPASS columns in a PostgreSQL database. Column metadata objects store information about columns (data type, size, etc.) and are responsible for creating object methods that manipulate column values. See the Rose::DB::Object::MakeMethods::Pg for more information on PostgreSQL's CHKPASS data type.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Column. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Column documentation for more information.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Pg, chkpass, ...</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Pg, chkpass, ...</dd> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Pg, chkpass, ...</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Column documentation for an explanation of this method map.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>cmp_suffix [STRING]</b></dt> 
<dd>Get or set the suffix used to form the name of the comparison method. See the documentation for the &quot;chkpass&quot; method type in Rose::DB::Object::MakeMethods::Pg for more information.</dd> 
<dt><b>encrypted_suffix [STRING]</b></dt> 
<dd>Get or set the suffix used to form the name of the accessor method for the encrypted version of the column value. See the documentation for the &quot;chkpass&quot; method type in Rose::DB::Object::MakeMethods::Pg for more information.</dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;chkpass&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
