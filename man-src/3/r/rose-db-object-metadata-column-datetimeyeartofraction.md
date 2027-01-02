---
title: "Rose::DB::Object::Metadata::Column::DatetimeYearToFraction(3)"
name: "rose-db-object-metadata-column-datetimeyeartofraction"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column-datetimeyeartofraction/"
description: "Rose::DB::Object::Metadata::Column::DatetimeYearToFraction – Datetime year to fraction column metadata."
---

<p>Rose::DB::Object::Metadata::Column::DatetimeYearToFraction – Datetime year to fraction column metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Column::DatetimeYearToFraction;
  $col = 
    Rose::DB::Object::Metadata::Column::DatetimeYearToFraction-&gt;new(...);
  $col-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for &quot;datetime year to fraction&quot; columns in a database. Column metadata objects store information about columns (data type, size, etc.) and are responsible for creating object methods that manipulate column values.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Column::Datetime. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Column::Datetime documentation for more information.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Date, datetime, &quot;type =&gt; 'datetime year to fraction', interface =&gt; 'get_set', ...&quot;</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Date, datetime, &quot;type =&gt; 'datetime year to fraction', interface =&gt; 'get', ...&quot;</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Date, datetime, &quot;type =&gt; 'datetime year to fraction', interface =&gt; 'set', ...&quot;</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Column documentation for an explanation of this method map.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>method_maker_class</b></dt> 
<dd>Returns Rose::DB::Object::MakeMethods::Date.</dd> 
<dt><b>method_maker_type</b></dt> 
<dd>Returns &quot;datetime&quot;.</dd> 
<dt><b>parse_value DB, VALUE</b></dt> 
<dd>Convert VALUE to the equivalent DateTime object suitable for storage in a &quot;datetime year to fraction&quot; column. VALUE maybe returned unmodified if it is a valid &quot;datetime year to fraction&quot; keyword or otherwise has special meaning to the underlying database. DB is a Rose::DB object that is used as part of the parsing process. Both arguments are required.</dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;datetime year to fraction&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
