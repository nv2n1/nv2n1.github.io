---
title: "Rose::DB::Object::Metadata::Column::Interval(3)"
name: "rose-db-object-metadata-column-interval"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column-interval/"
description: "Rose::DB::Object::Metadata::Column::Interval – Interval column metadata."
---

<p>Rose::DB::Object::Metadata::Column::Interval – Interval column metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Column::Interval;
  $col = Rose::DB::Object::Metadata::Column::Interval-&gt;new(...);
  $col-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for interval columns in a database. Column metadata objects store information about columns (data type, size, etc.) and are responsible for creating object methods that manipulate column values.</p>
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
<dt><b>end_of_month_mode MODE</b></dt> 
<dd>This mode determines how math is done on duration objects. If defined, the &quot;end_of_month&quot; setting for each DateTime::Duration object created by this column will have its mode set to MODE. Otherwise, the &quot;end_of_month&quot; parameter will not be passed to the DateTime::Duration constructor. <p>Valid modes are &quot;wrap&quot;, &quot;limit&quot;, and &quot;preserve&quot;. See the documentation for DateTime::Duration for a full explanation.</p> </dd> 
<dt><b>parse_value DB, VALUE</b></dt> 
<dd>Convert VALUE to the equivalent DateTime::Duration object. VALUE maybe returned unmodified if it is a valid interval keyword or otherwise has special meaning to the underlying database. DB is a Rose::DB object that is used as part of the parsing process. Both arguments are required.</dd> 
<dt><b>scale [INT]</b></dt> 
<dd>Get or set the integer number of places past the decimal point preserved for fractional seconds. Defaults to 0. <p>Returns &quot;interval&quot;.</p> </dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;interval&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
