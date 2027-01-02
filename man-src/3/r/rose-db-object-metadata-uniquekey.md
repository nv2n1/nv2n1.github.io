---
title: "Rose::DB::Object::Metadata::UniqueKey(3)"
name: "rose-db-object-metadata-uniquekey"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-uniquekey/"
description: "Rose::DB::Object::Metadata::UniqueKey – Unique key metadata."
---

<p>Rose::DB::Object::Metadata::UniqueKey – Unique key metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::UniqueKey;
  $uk = Rose::DB::Object::Metadata::UniqueKey-&gt;new(
          columns =&gt; [ 'name', 'color' ]);
  MyClass-&gt;meta-&gt;add_unique_key($uk);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for unique keys in a database table. Each unique key is made up of one or more columns.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>add_column [COLUMNS]</b></dt> 
<dd>This method is an alias for the add_columns method.</dd> 
<dt><b>add_columns [COLUMNS]</b></dt> 
<dd>Add COLUMNS to the list of columns that make up the unique key. COLUMNS must be a list or reference to an array of column names or Rose::DB::Object::Metadata::Column-derived objects.</dd> 
<dt><b>columns [COLUMNS]</b></dt> 
<dd>Get or set the list of columns that make up the unique key. COLUMNS must a list or reference to an array of column names or Rose::DB::Object::Metadata::Column-derived objects. <p>This method returns all of the columns that make up the unique key. Each column is a Rose::DB::Object::Metadata::Column-derived column object if the unique key's parent has a column object with the same name, or just the column name otherwise. In scalar context, a reference to an array of columns is returned. In list context, a list is returned.</p> </dd> 
<dt><b>column_names</b></dt> 
<dd>Returns a list (in list context) or reference to an array (in scalar context) of the names of the columns that make up the unique key.</dd> 
<dt><b>delete_columns</b></dt> 
<dd>Delete the entire list of columns that make up the unique key.</dd> 
<dt><b>name [NAME]</b></dt> 
<dd>Get or set the name of the unique key. This name should be unique among all unique keys for a given table. Traditionally, it is the name of the index that the database uses to maintain the unique key, but practices vary. If left undefined, the default value is a string created by joining the column_names with underscores.</dd> 
<dt><b>parent [META]</b></dt> 
<dd>Get or set the Rose::DB::Object::Metadata-derived object that this unique key belongs to.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
