---
title: "Rose::DB::Object::Metadata::Column::Array(3)"
name: "rose-db-object-metadata-column-array"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column-array/"
description: "Rose::DB::Object::Metadata::Column::Array – Array column metadata."
---

<p>Rose::DB::Object::Metadata::Column::Array – Array column metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Column::Array;
  $col = Rose::DB::Object::Metadata::Column::Array-&gt;new(...);
  $col-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for array columns in a database. Column metadata objects store information about columns (data type, size, etc.) and are responsible for creating object methods that manipulate column values.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Column. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Column documentation for more information.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, array, ...</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, array, ...</dd> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, array, ...</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Column documentation for an explanation of this method map.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>dimensions [ARRAYREF]</b></dt> 
<dd>Get or set the dimensions of the column as a reference to an array of integer dimensions.</dd> 
<dt><b>parse_value DB, VALUE</b></dt> 
<dd>Parse VALUE and return a reference to an array containing the array values. DB is a Rose::DB object that is used as part of the parsing process. Both arguments are required.</dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;array&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
