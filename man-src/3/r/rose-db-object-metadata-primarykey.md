---
title: "Rose::DB::Object::Metadata::PrimaryKey(3)"
name: "rose-db-object-metadata-primarykey"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-primarykey/"
description: "Rose::DB::Object::Metadata::PrimaryKey – Primary key metadata."
---

<p>Rose::DB::Object::Metadata::PrimaryKey – Primary key metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::PrimaryKey;
  $pk = Rose::DB::Object::Metadata::PrimaryKey-&gt;new(
          columns =&gt; [ 'id', 'type' ]);
  MyClass-&gt;meta-&gt;primary_key($pk);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for primary keys in a database table. Each primary key is made up of one or more columns.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>add_column [COLUMNS]</b></dt> 
<dd>This method is an alias for the add_columns method.</dd> 
<dt><b>add_columns [COLUMNS]</b></dt> 
<dd>Add COLUMNS to the list of columns that make up the primary key. COLUMNS must be a list or reference to an array of column names or Rose::DB::Object::Metadata::Column-derived objects.</dd> 
<dt><b>columns [COLUMNS]</b></dt> 
<dd>Get or set the list of columns that make up the primary key. COLUMNS must a list or reference to an array of column names or Rose::DB::Object::Metadata::Column-derived objects. <p>This method returns all of the columns that make up the primary key. Each column is a Rose::DB::Object::Metadata::Column-derived column object if the primary key's parent has a column object with the same name, or just the column name otherwise. In scalar context, a reference to an array of columns is returned. In list context, a list is returned.</p> </dd> 
<dt><b>column_names</b></dt> 
<dd>Returns a list (in list context) or reference to an array (in scalar context) of the names of the columns that make up the primary key.</dd> 
<dt><b>delete_columns</b></dt> 
<dd>Delete the entire list of columns that make up the primary key.</dd> 
<dt><b>name [NAME]</b></dt> 
<dd>Get or set the name of the primary key. Traditionally, this is the name of the index that the database uses to maintain the primary key, but databases vary. If left undefined, the default value is &quot;primary_key&quot;.</dd> 
<dt><b>parent [META]</b></dt> 
<dd>Get or set the Rose::DB::Object::Metadata-derived object that this primary key belongs to.</dd> 
<dt><b>sequence_names [NAMES]</b></dt> 
<dd>Get or set the list of database sequence names (if any) used to generate values for the primary key columns. The sequence names must be in the same order as the columns. NAMES may be a list or reference to an array of sequence names. Returns a list (in list context) or reference to the array (in scalar context) of sequence names.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
