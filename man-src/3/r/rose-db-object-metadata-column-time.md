---
title: "Rose::DB::Object::Metadata::Column::Time(3)"
name: "rose-db-object-metadata-column-time"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column-time/"
description: "Rose::DB::Object::Metadata::Column::Time – Time column metadata."
---

<p>Rose::DB::Object::Metadata::Column::Time – Time column metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Column::Time;
  $col = Rose::DB::Object::Metadata::Column::Time-&gt;new(...);
  $col-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for time columns in a database. Column metadata objects store information about columns (data type, size, etc.) and are responsible for creating object methods that manipulate column values.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Column. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Column documentation for more information.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, date, ...</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Time, date, ...</dd> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Time, date, ...</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Column documentation for an explanation of this method map.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>parse_value DB, VALUE</b></dt> 
<dd>Convert VALUE to the equivalent Time::Clock object. VALUE maybe returned unmodified if it is a valid time keyword or otherwise has special meaning to the underlying database. DB is a Rose::DB object that is used as part of the parsing process. Both arguments are required.</dd> 
<dt><b>precision [INT]</b></dt> 
<dd>Get or set the precision of the time value. The precision is the total count of digits in the whole time. For example, 12:34 has a precision of 4, and 12:34:56.12 has a precision of 8. The precision value must be 2, 4, or greater than or equal to 6. The default precision is 6. When the precision is set, the scale is also set automatically.</dd> 
<dt><b>scale [INT]</b></dt> 
<dd>Get or set the integer number of places past the decimal point preserved for fractional seconds. The default scale is 0. When the scale is set, the precision is also set automatically. <p>Returns &quot;time&quot;.</p> </dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;time&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
