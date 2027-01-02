---
title: "Rose::DB::Object::Metadata::Column::Scalar(3)"
name: "rose-db-object-metadata-column-scalar"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-column-scalar/"
description: "Rose::DB::Object::Metadata::Column::Scalar – Scalar column metadata."
---

<p>Rose::DB::Object::Metadata::Column::Scalar – Scalar column metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Column::Scalar;
  $col = Rose::DB::Object::Metadata::Column::Scalar-&gt;new(...);
  $col-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for scalar columns in a database. Column metadata objects store information about columns (data type, size, etc.) and are responsible for creating object methods that manipulate column values.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Column. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Column documentation for more information.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, &quot;interface =&gt; 'get_set', ...&quot;</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, &quot;interface =&gt; 'get', ...&quot;</dd> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, &quot;interface =&gt; 'set', ...&quot;</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Column documentation for an explanation of this method map.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>check_in [ARRAYREF]</b></dt> 
<dd>Get or set a reference to an array of valid column values.</dd> 
<dt><b>default VALUE</b></dt> 
<dd>Get or set the default value for the column.</dd> 
<dt><b>init_method [NAME]</b></dt> 
<dd>Get or set the name of the &quot;init&quot; method. See the documentation for the &quot;scalar&quot; method type in Rose::DB::Object::MakeMethods::Generic for more information.</dd> 
<dt><b>length [INT]</b></dt> 
<dd>Get or set the length of the column in characters.</dd> 
<dt><b>overflow [BEHAVIOR]</b></dt> 
<dd>Get or set the setting that determines the behavior when the column value is greater than length characters. Valid values for BEHAVIOR are:</dd>
</dl> <dl> 
<dt><b>fatal</b></dt> 
<dd>Throw an exception.</dd> 
<dt><b>truncate</b></dt> 
<dd>Truncate the column value to the correct length.</dd> 
<dt><b>warn</b></dt> 
<dd>Print a warning message.</dd>
</dl> <p>The default value is &quot;fatal&quot;.</p> <dl> 
<dt><b>type</b></dt> 
<dd>Returns &quot;scalar&quot;.</dd> 
<dt><b>with_init [BOOL]</b></dt> 
<dd>Get or set the flag that determines whether or not the method created by make_method() will include an &quot;init&quot; method as well. See the documentation for the scalar method type in Rose::DB::Object::MakeMethods::Generic for more information.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
