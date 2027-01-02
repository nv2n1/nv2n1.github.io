---
title: "Rose::DB::Object::Metadata::Column::Bitfield(3)"
name: "rose-db-object-metadata-column-bitfield"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column-bitfield/"
description: "Rose::DB::Object::Metadata::Column::Bitfield – Bitfield column metadata."
---

<p>Rose::DB::Object::Metadata::Column::Bitfield – Bitfield column metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Column::Bitfield;
  $col = Rose::DB::Object::Metadata::Column::Bitfield-&gt;new(...);
  $col-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for bitfield columns in a database. Column metadata objects store information about columns (data type, size, etc.) and are responsible for parsing, formatting, and creating object methods that manipulate column values.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Column. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Column documentation for more information.</p>
<p><b>Important note:</b> if you are using MySQL 5.0.3 or later, you <i>must</i> allow inline column values in any Rose::DB::Object-derived class that has one or more bitfield columns. (That is, columns that use the &quot;BIT&quot; data type.) This requirement may be relaxed in the future.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, bitfield, ...</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, bitfield, ...</dd> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, bitfield, ...</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Column documentation for an explanation of this method map.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>bits [INT]</b></dt> 
<dd>Get or set the number of bits in the column.</dd> 
<dt><b>parse_value DB, VALUE</b></dt> 
<dd>Convert VALUE to the equivalent &quot;Bit::Vector&quot; object. The return value of the column object's bits() method is used to determine the length of the bitfield in bits. DB is a Rose::DB object that is used as part of the parsing process. Both arguments are required.</dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;bitfield&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
